# Critic report, Chapter 12 (Systems and software), round 1

Date: 2026-12-04. Reviewed: `docs/12_systems_and_software.md` (6,840 words of prose excluding tables, code, citations and Sources; 2,060 words in tables; within the 7,000 ceiling) against `research/QUALITY_RUBRIC.md` (all 30 items), `research/WRITING_PLAN.md` sections 0, 1, 1.1 and the Chapter 12 brief, `docs/CHAPTER_AUTHORING_GUIDE.md`, `docs/STYLE_GUIDE.md`, with `research/claims_12.md`, `research/bibliography_12.md`, `research/open_issues_12.md` as evidence. No file other than this one was changed.

Limits of this review: `bookengine` is not installed in this environment, so `fetch_eu_law` could not be run. Legal points below are marked "to verify with the tool". The YAML artefact parses (46 lines). The chapter has no em-dashes and no rhetorical questions.

Counts: 36 objections, 25 SUBSTANTIVE (S1 to S25), 11 COSMETIC (C1 to C11). The chapter cannot close in round 1.

What passes and need not be reopened: the scope sentence is given once (item 5); announced against shipping is handled well in Table 12.1 (Gaudi 3, TPU 8t, Trn2 preview, HGX Rubin NVL8, Helios without unit counts); the CUDA clause and the French opinion are framed as concern and not as finding (item 19); the 1.2 MW and 2 MW arithmetic is shown with inputs, and shelf capacity is kept apart from consumption (item 26); every Table 12.1 row carries a limitation; the three future labels are used in most places.

---

## SUBSTANTIVE

**S1. Item 1. The research question presupposes its answer and asks for a quantity the evidence cannot give.**
Location: the box under the opening paragraph, "how much of that dependence sits in the software below the framework, where a framework's abstraction of the hardware does not reach?"; Answer in brief, "Dependence sits below the framework, in kernels, collectives, translation tools and licence terms."
Problem: "how much" asks for a measure; the chapter itself says no porting effort, scaling or switching cost was measured. "Where a framework's abstraction does not reach" assumes the location the counter-position denies. The Answer states a place, not an amount.
Resolve: ask an answerable question, for example "Where does a buyer's dependence on a system's software sit, and what evidence exists on the cost of leaving it?", and make the Answer say "documented as presence, not measured as cost".

**S2. Items 2, 4, 23. "Lock-in" is never defined, and the evidence in Section 4 shows presence of proprietary components, not a cost of leaving.**
Location: Section 4 opening, "the dependence is concrete and documented in five places"; proposition 4; heading "Lock-in sits below the framework".
Problem: none of the five places shows a switching cost. Kernels: a same-vendor generational gain (S18). Closed components: Table 12.2 says the TensorRT-LLM licence is "not a restriction shown in practice". Translation tools: "no measurement of the manual work was found". Collectives: "the pages opened do not state compatibility with NCCL, and no independent scaling measurement was found", which is an absence of evidence listed as documented evidence (and collectives are Chapter 11's). Licence: "no legal reading". "Lock-in", "dependence", "dependency" (T5), "portability", "exit" and "optionality" are used as if interchangeable.
Resolve: define dependence (a component with no equivalent on a second platform) and lock-in (the cost of leaving it, at a stated date) once, in Section 4. Retitle proposition 4 "Dependence sits below the framework", say that cost is unmeasured, and drop collectives from the "documented" list or give it evidence.

**S3. Item 3. The counter-position is not at its strongest, and the answer is aimed at a kernel author, not at the buyer.**
Location: Section 7, paragraphs 1 and 3 (reason 2).
Problem: the strongest version is missing. A buyer who consumes tokens through an API, or who runs an open-weight model on vLLM or SGLang, never touches kernels, HIPIFY, TensorRT-LLM binaries or the TPU instruction set. Those layers are the supplier's engineering burden and reach the buyer only as price, throughput and availability, which the token ledger already measures. The chapter's own usage-mode table concedes "no hardware choice" for Modes 1 to 3 and Nordvik "rents capacity", but this is not used in the counter-position. Reason 2 (Hopper kernels, TPU ISA, TensorRT-LLM binaries, HIPIFY, licence clause) answers a developer writing kernels, not the buyer. Reason 5 (the evidence is HPC proxies) also undermines the book's own evidence and is not acknowledged as cutting both ways.
Resolve: add the buyer-view argument to the counter-position, then answer it by mapping layer to buyer type and usage mode: which buyers touch which layer, and how supplier-side dependence passes through as price or availability. Say that reason 5 weakens both sides.

**S4. Items 3, 7, 25. "The gap narrowed" and "direction of travel" rest on unlike comparisons; "widening quickly" has no series behind it.**
Location: Section 3 ("large in December 2024, present in October 2025, and absent in one configuration and present in another in February 2026"); Section 7 concession ("the gap in the open measurements narrowed between December 2024 and February 2026"; "coverage is wide, documented and widening quickly"; "right about the API and the direction of travel"); Summary ("narrowed").
Problem: December 2024 is multi-node training, MI300X against H100 and H200, public stable builds, with AMD engineers helping. October 2025 and February 2026 are inference, MI355X against B200, other engines. Different workload class (W1 against W3), hardware generation, benchmark design. Two of three rows are the same hardware, but different configurations. A trend is asserted across three non-comparable points (rubric 25, like with like). "Widening quickly" has no dated coverage series; only one snapshot (2026-12-04) is recorded.
Resolve: state that the three results are not comparable and delete "narrowed" from Section 7 and the Summary, or restrict it to the MI355X pair and call it two configurations. Delete "widening quickly" and "direction of travel", or add two dated snapshots of coverage.

**S5. Items 4, 10, 12, 25. The efficiency evidence is concentrated in one commercial analyst and one vendor, and the scope of the MLPerf comparison contradicts the chapter's own thesis.**
Location: Table 12.3 (three of five rows from SemiAnalysis: 1227, 1228, 1249; two from AMD: 1229, 1230); the "Four limits" paragraph.
Problem: the E1 evidence is one publisher, partly paywalled, partly read (100,000 of 129,000 characters), with random inputs and TDP-estimated power. The chapter never says the E1 base is a single source. There is no NVIDIA, Google or AWS efficiency evidence, so the counter-position and the answer both rest on AMD and one analyst. A GPU vendor's rival would say AMD's ratios are selected. The MLPerf rows compare single-node MI355X with a B300, while Section 1 argues the rack, not the node, is the unit for the largest parts (unlike scope, not flagged). `open_issues_12.md` records that official tables were not opened and that `mlcommons/inference_results_v6.0` and `_v6.1` exist on GitHub; the chapter has not used that route.
Resolve: say in Section 3 that all E1 efficiency evidence comes from one publisher. Obtain the MLCommons result tables (GitHub results repositories) and add NVIDIA's rack-scale entries, or cut the MLPerf rows from carrying any conclusion. Add the scope caveat for single-node comparisons.

**S6. Items 8, 9. The Davis et al. evidence is used for more than the ledger verified.**
Location: Section 7, "portable programming models reached rough parity with native code in a number of cases in the peer-reviewed study"; Section 3, the SYCL quotation.
Problem: ledger row 12B-44 verifies one parity statement only: OpenMP, twelve of twenty-five cases. SYCL, RAJA and Kokkos cell values were "not mapped reliably" and not recorded. Row 12B-21 says the study is "evidence for the counter-position that portable models reach rough parity in many cases", which is stronger than 12B-44. "Most consistently achieves performance portability" is the Pennycook metric (harmonic mean of efficiencies), not parity.
Resolve: restrict the sentence to OpenMP, twelve of twenty-five, or read Figure 5 and add the verified cells to the ledger; state that the metric is not parity.

**S7. Items 2, 17, 21. Proposition 1 generalises from one vendor's own-brand offer and asserts an order of decision that no source shows.**
Location: proposition 1; Section 1 title; Section 1 "What a reference architecture fixes"; Answer in brief sentence 1.
Problem: the evidence is NVIDIA's DGX SuperPOD reference architectures (E3, "NVIDIA's description of its own offer", no price, lead time or exit terms), a vendor design-intent quote (E4) and a Dell statement. No buyer-side evidence and no market share exist ("the book does not say that the rack has displaced the node"). "The largest parts" is undefined. "Before the buyer has chosen a site" asserts a sequence of decisions that is not evidenced and is contradicted by Nordvik (rents) and Hansa (colocation estate). The chapter's own sources show other designs (Mt. Diablo power racks, AMD Helios in OCP Open Rack Wide), so the DGX RA does not "fix" a rack bought through an OEM or a cloud.
Resolve: define "the largest parts"; restrict the claim to "vendor reference architectures for rack-scale parts specify fabric, storage and facility envelope for that vendor's own-brand systems"; state that buyer practice is not evidenced; delete or label "before the buyer has chosen a site" as the book's inference.

**S8. Items 17, 21, 25. T3 is declared "supported" on evidence that does not bear on the claim, and the power figure has an unstated boundary problem.**
Location: Section 1, "For T3 this is the finding in narrow form"; Summary paragraph 1, "For T3 that is supported for rack-scale parts"; "What this means" 1.
Problem: T3 says buildings are slower than chips (build, permit and grid time against replacement cycle). The chapter shows one vendor's SU thermal design power rising from 1.2 MW to about 2 MW between two documents with different dates and boundaries. It has no data on how long buildings take (the chapter says no lead time was found). A requirement rising is not evidence that buildings lag. A data-centre operator would also say that thermal design power is neither provisioned electrical capacity nor facility load at the wall: three power shelves of 110 kW give 330 kW per rack, 2.64 MW per eight racks, above the "about 2 MW" used; no PUE, no N+N redundancy, no networking and storage racks. OEM GB200 racks are quoted higher than 120 kW (`open_issues_12.md` item 3), yet the T3 argument is built on the DGX figure. "The step is about two thirds" is a ratio of unlike boundaries; per rack the same documents imply about 150 kW to 250 kW (1.67 times) or 120 kW to 250 kW (2.1 times), depending on the baseline.
Resolve: Summary: "T3: open for this chapter; it shows the requirement rose, Chapters 16 and 17 test the time". Delete "this is the finding". Give both bounds (TDP and shelf capacity) with arithmetic and say the facility load at the wall is not stated by NVIDIA.

**S9. Item 17. The book's own conclusions appear in body sections, and one is unsupported.**
Location: Section 1 "For T3 this is the finding"; Section 5 "That is the book's reading of Table 12.4: a second platform needs a second set of those components"; Section 6 "a fork keeps the option open and puts the maintenance on whoever holds it", "Open is a gradation"; Section 7 final verdict ("On this evidence the counter-position is right about the API..."); Section 8 EuroHPC "This is the book's synthesis" and "The following is the book's inference".
Problem: rubric 17 confines the book's conclusions to "What this means" and the Summary. The Section 5 conclusion is also unsupported: the text says "AMD and Intel counterparts were not examined", and `open_issues_12.md` part C item 5 confirms it, yet Recommendation 4 states the general claim.
Resolve: move inferences to "What this means" or keep the sentences strictly as reports. For Section 5, examine the AMD GPU Operator and ROCm DRA driver, or delete the claim and Recommendation 4's second sentence.

**S10. Items 2, 8, 12. Proposition 5 is an absence claim from product documentation, and the search is not described.**
Location: Section 5 and Table 12.4; Answer in brief ("no measured utilisation gain was found"); Recommendation 4.
Problem: eight rows of documentation (E3, E4) were read; no utilisation measurement is "found", but the peer-reviewed and operator literature on GPU-cluster scheduling (gang scheduling, topology-aware placement, fair sharing, with measured utilisation) was not searched. The ledger shows no such search (`open_issues_12.md` part C item 4). A data-centre operator or scheduling researcher would cite published cluster studies first. The section is a survey (rubric 2) with a null result that follows from the choice of source type.
Resolve: search and cite the scheduling literature (propose entries, verify before adding), or restate the proposition as "vendor and project documentation states mechanisms and gives no numbers", remove "no measured gain was found" from the Answer, the Summary and Recommendation 4, and describe the search once.

**S11. Item 2. Propositions 2, 6 and 7 are not claims that can be wrong, or are not supported.**
Location: "What this chapter argues" 2, 6, 7; Sections 2, 6, 8.
Problem: (2) The four-layer stack is the book's own taxonomy with no source; Table 12.2 says "None is a measurement"; "each has its own boundary of portability" is not shown for any layer (Triton straddles compiler and kernel; XLA is compiler and framework backend; engines contain kernels). (6) "Open stacks lower the price of leaving": Section 6 shows only that a licence permits forking; no evidence that leaving is cheaper, and its own text says the cost "cannot be quantified". (7) Two propositions in one (Article 42 allows functional specification; sovereignty instruments assess cloud, not accelerators); the second is a scope observation. "One to a section" is wrong: seven propositions, eight sections, and proposition 7 maps to Section 8.
Resolve: recast 2 as a claim that can fail (for example, "portability claims at one layer do not transfer to the next, tested by Table 12.2 and 12.3") or cut it to a definition; reword 6 to what is shown ("an open licence permits a second path; it does not remove the cost"); split or reword 7; fix the "one to a section" sentence.

**S12. Item 18. The mapping of Article 42(5) to a buyer-run test is not secure, and the tender mechanics are muddled.**
Location: Section 8 "Public procurement" last paragraph; practical guide Purpose ("in a public tender, for a claim of equivalence"); Nordvik paragraph ("The result goes into the tender ... as the proof under Article 42(5)").
Problem (to verify with `bookengine run fetch_eu_law get procurement --article 42`): (a) as I read the Directive, paragraph 5 applies where the authority used the option of referring to standards under paragraph 3(b); the chapter recommends functional requirements (paragraph 3(a)) "with 'or equivalent'", which mixes the options. (b) Paragraph 5 puts the proof on the tenderer, "in its tender". The chapter treats the buyer's own pre-tender test as "the proof" and as "an appropriate means for the authority to evaluate such proof". These are different documents with different authors. (c) Publishing incumbent and candidate results by platform name in tender documents may itself approach paragraph 4 (reference to a make or source). (d) Ledger row 12C-26 says the use is "the book's inference"; the Nordvik paragraph states it as the procedure.
Resolve: separate two uses: the buyer's test to derive functional requirements and a test method the authority will apply; and the tenderer's proof under paragraph 5 against those requirements. State the conditions of paragraph 5 as read from the tool, and say who bears the burden.

**S13. Item 18. Legal statements without instrument and article.**
Location: Hansa paragraph: "the third-party risk file that DORA, named among Hansa's constraints, makes relevant"; Nordvik: "data residency for health and social-care records as a separate requirement".
Problem: DORA is invoked with no regulation number, no article and no ledger row; the implication that an exit rehearsal serves as evidence in a third-party risk file is a legal-adjacent claim. No verification via the tool.
Resolve: cite Regulation (EU) 2022/2554 and the article on exit strategies (verify), or reduce to "Hansa's own third-party risk process" with no regulatory attribution; mark the data-residency sentence as illustration.

**S14. Items 18, 21. Technical specification, award criterion and life-cycle cost are not distinguished.**
Location: Section 8; practical guide; Nordvik ("functional requirements at the ledger terms"); Recommendation 5.
Problem: "Euro per million tokens" is a cost, and in the Directive cost-effectiveness enters through award criteria and life-cycle costing, not through Article 42 technical specifications (to verify: `fetch_eu_law get procurement --article 67` and `--article 68`). A procurement lawyer would raise this first: a tender cannot meet its cost objective by writing a cost ratio as a technical specification, and the chapter does not say where each ledger term belongs.
Resolve: say which ledger terms are technical requirements (tokens per second at a latency target, quality tolerance), which are award criteria (euro per million tokens), and what the Directive says about each (verified).

**S15. Items 12, 13, 8. Draft and process notes remain in the book text, and daggered quotations remain unverified.**
Location: "Four limits apply throughout" ("returned by a page-extraction tool", "to be re-compared with the live pages before print"); Section 6 ("NVIDIA is not among those listed as extracted, which is to be confirmed on the members page"); Section 1 ("read as a Business Wire copy because Dell's own site blocked automated clients"; "The name NVL144, which appeared in secondary reports, occurs in no NVIDIA document opened"); Section 8 ("the engine's statute tool, which does not list it").
Problem: these are writer-toolchain notes, not statements about the evidence, and some are open verification items (UXL membership; † quotations: "CUDA moat", "literally still uses a fork", vLLM, SGLang, TorchTPU, ONNX, MLIR, RCCL, HIPIFY, Neuron). The NVL144 sentence cites no source for "secondary reports". Rubric 12 requires zero unverified items, or removal, or `open_issues_12.md`.
Resolve: re-open and re-compare each † quotation, then delete the process notes. Keep only limits that describe the evidence (vendor-authored; MLPerf via AMD). Delete the NVL144 sentence or cite one.

**S16. Items 8, 12. Ledger rows do not support the exact claim for a few figures.**
Location: Section 8 "used in an April 2026 contract of EUR 180 million to four providers" (cited 1279); Section 5 "Kubernetes v1.37, the current minor on 2026-12-04" (1264); Section 1 "a record AI backlog".
Problem: 12C-35's limitation says award details "come from a search summary, not read on the page"; 12C-07 records the release table as read "through summariser", no verbatim; 12A-30's quotation does not contain "record". These carry ledger status but not source verification.
Resolve: verify against the primary page or remove the figure; quote the word "record" if it is the source's.

**S17. Items 9, 16, 25. Grade drift and non sequiturs around the 28 and 38 per cent figures and the AMD fork.**
Location: Section 6 "which is how AMD maintained its own vLLM branch in early 2026"; Section 6 "the 28 and 38 per cent software gains of Section 3 show that work continues for months after a first port"; practical guide Defaults, "The six-month retest interval follows Section 3".
Problem: (a) The fork claim is an E5 analyst statement (12B-26, "the situation has probably changed") stated as fact with no grade and no caveat. (b) The gains are an AMD vendor report (E4) of software maturation between two MLPerf rounds on one platform, not evidence about the work after a port. (c) The same paragraph says "none [of the numbers] comes from a source" and then says the interval "follows" one vendor's report on one model.
Resolve: attribute and grade the fork statement and carry the caveat; replace (b) with "software on one platform kept improving between two rounds"; say the six-month interval is a default informed by one vendor report.

**S18. Items 9, 25. The FlashAttention-3 argument does not follow, and the TPU instruction-set point is weak.**
Location: Section 4 Kernels; Section 7 reason 2.
Problem: FA3 against FA2 on an H100 (740 TFLOPs, 75 against 35 per cent utilisation) is a same-vendor generational gain; the chapter's own Table 12.2 shows AMD paths for the FA2 interface and FA4 supporting Blackwell. It shows Hopper-generation specificity, which also affects NVIDIA buyers, not a vendor lock penalty. "The distance between a portable kernel generation and an architecture-specific one" is not measured. The source is an arXiv preprint, abstract read only, so E2 ("standard or peer-reviewed") is not supported by what was read; the authors' own figures are closer to E4. A proprietary TPU instruction set is the normal condition for every accelerator ISA; the lock-in point is the kernel language (Pallas, Helion), not the ISA.
Resolve: describe FA3 as a within-vendor generational specificity; regrade or confirm venue and read the method; reframe the TPU point on kernel languages.

**S19. Item 23. Terms are used in two senses.**
Location: Section 2, Figure 12.1, glossary entry "Software stack layers"; Section 1 scope definitions and Table 12.1; Section 2 heading "each has its own exit".
Problem: (a) "Layer" is the series' L1 to L5 (**L1 Silicon** and so on) and also "four layers" of the software stack. (b) "Pod or scalable unit (SU, racks joined by a scale-out fabric)" in Section 1, but Table 12.1 calls Ironwood and Trainium3 UltraServer "pod", which are scale-up domains (12A-23 limitation says so); "SU" (NVIDIA's scalable unit), "SuperPOD" and Google's "superpod" are also different things. (c) "Portability" is API-level execution and also efficiency parity. (d) "Exit", "boundary of portability" and "switching" overlap.
Resolve: rename the software tiers ("stack levels"), define pod once as scale-up or scale-out and relabel the rows, keep "portability" to one sense and use "execution" and "efficiency parity" for the others.

**S20. Items 6, 21. The chapter repeats concepts whose home is another chapter, while stating it does not.**
Location: opening paragraph ("does not cover ... the fabric (Chapter 11), cooling (Chapter 16) or the cost model (Chapter 21)"); Table 12.1 columns (130 TB/s, 260 TB/s, 45 degrees Celsius); Section 1 Mt. Diablo (plus or minus 400 VDC, 800 kW to 1 MW); Uptime, TIA and EN 50600 classes; Section 4 Collectives; Section 8 EuroHPC systems.
Problem: the ledger rows themselves say "Chapter 16 owns power: use one line", "Chapter 11 owns interconnect", "Chapter 16 owns cooling: use one line". The Mt. Diablo sentence is not one line. Facility classes belong with Chapter 17. EuroHPC systems and "who in Europe can train what" are Chapter 13's brief. Rubric 6 treats this as substantive.
Resolve: cut to pointers; keep only that the reference architecture states these. Keep EuroHPC to the one sentence that bears on the portability question, with a pointer to Chapter 13.

**S21. Items 1, 17, 21. The Summary adds claims and does not match the Answer in brief.**
Location: Summary paragraph 3 ("the ranking of two platforms for a workload can change within two quarters"); Summary last sentence ("the first workload class to which these systems are applied at scale"); Answer in brief against Summary.
Problem: (a) The body shows the throughput of one platform rising; it shows no change of ranking between platforms. (b) The Chapter 13 sentence is a new, unsupported claim with a superlative, and is also false by the chapter's own evidence if inference runs at scale (Dell, Anthropic). (c) The Answer in brief lacks T1, T3 and the European procurement result; the Summary lacks the stand-alone orchestration finding. (d) "Commission's framework records ..." appears in the Summary but not the Answer (S22). The Summary says T1 is "qualified" and T5 "supported in part and weakened in part", not the three terms (supported, weakened, open) that rubric 21 asks for.
Resolve: delete the ranking sentence, or support it with a ranking change; delete the Chapter 13 closing claim or replace it with a neutral pointer; reconcile the Answer and Summary line by line; use supported, weakened or open for each of T1, T3, T5.

**S22. Items 9, 25. The Commission's evaluators' lesson is raised to a framework position.**
Location: Section 8 Sovereignty instruments ("the Commission's framework records that dependence on chips keeps full sovereignty out of reach"); Summary; Recommendation 7 ("The Commission's framework treats full sovereignty as out of reach").
Problem: the source (12C-38) is a "lessons learnt" line from the tender evaluators: SEAL-4 "not today relevant" given dependence on chips and hardware, "relaxing the level SEAL-4, at least temporarily". The ledger says "not a policy position". The body hedges once; the Summary and Recommendation 7 drop the hedge.
Resolve: attribute to the implementation guidance's lessons for one tender in every place; soften the verbs.

**S23. Items 21, 22. The chapter does not check Chapter 1's disconfirming observations, and its claim to test T1 conflicts with its Summary.**
Location: opening paragraph ("It tests T1 ..."); Summary paragraph 3 ("T1 is qualified and not tested directly").
Problem: the plan states what would show each part wrong (T1: one architecture matching the best of the others on cost and energy per token across W1 to W4 at stated latency, independently measured; T5: supply, controls and software lock-in having no measurable effect on delivery times or cost; T3: facilities delivered faster than the chip cycle). The SemiAnalysis February 2026 "match" is directly relevant to the T1 falsifier and is not tested against it by name (it is one configuration, no cost or energy). The T5 falsifier is not named; the chapter says no cost is measured, which means it cannot show an effect either way.
Resolve: for each of T1, T3 and T5, name the Chapter 1 falsifier in the Summary and say whether this chapter's evidence meets it.

**S24. Items 26, 27, 4. The practical guide cannot be executed by the buyers it names, and its thresholds are unsourced.**
Location: Practical guide, steps 4, 6, 7, Roles; YAML (`thresholds`, `porting`, `exit`, `evidence`); Nordvik paragraph.
Problem: Nordvik rents capacity, yet step 6 requires joules per token at the wall, tokens per rack, "the largest multi-node job the contract covers" and a third platform for exit rehearsal; a cloud tenant cannot meter the wall. No effort, cost or time estimate for the test is given, although Section 6 says the cost of optionality cannot be quantified. Thresholds (0.70, 0.90, 1.25, 0.01, 10 engineer-days, 48 hours) are declared defaults, but "pass or fail" is built on them. E1 requires a "published method"; the YAML says "stated method". Rehearsing exit "back on the incumbent" is not an exit. `context_tokens: 8192` is pinned while the decode workload uses 1,024 input tokens, which is ambiguous.
Resolve: give two variants (rented and owned) with what is measurable in each; give an effort estimate marked as assumption; fix the E1 wording; drop "back on the incumbent"; clarify context.

**S25. Items 4, 8, 25. Absence claims about cloud-only access and OEM variation favour one side and are not evidenced.**
Location: Section 1 "Other routes": "Google's TPUs and AWS's Trainium parts reach a buyer as cloud services, so ... the buyer cannot take the rack"; Table 12.1 GB200 row ("OEM racks differ and were not opened").
Problem: a universal negative from a documentation page (12A-24: "Capacity to buy outside Google Cloud is not offered") is stated as fact in the chapter's text. A rival's expert would challenge it. OEM GB200 racks are noted as higher power in the open issues but not in the chapter, so the rack-power baseline leans low.
Resolve: say "the sources opened describe cloud services only"; give the OEM range as unverified (`open_issues_12.md` item 3) or open one OEM datasheet.

---

## COSMETIC

**C1. Item 7. Superlatives.** "a record AI backlog" (S16), "the largest documented movement, 28 and 38 per cent" (a ranking over five selected rows), "the most concrete account of residual porting work found", "widely licensed" and "numerous". Add the source's word and date or rephrase ("the largest of the movements recorded in Table 12.3").

**C2. Item 24. Anthropomorphism.** "Scheduling decides how much of the purchased capacity does work" (Section 5); "the scheduler ... takes its knowledge of a rack's NVLink domain from the vendor's components"; "the instrument decides it" (Section 8); "the Commission's framework treats". Use determines, obtains, provides, states.

**C3. Item 30. Diagram.** The caption says "the unit of purchase from board to cluster" but `diagram_12_systems_software.mmd` shows only the software stack and one "Rack-scale system and facility envelope" box; board, node, pod and cluster are absent. The stack drawn restates Section 2 and adds nothing the text does not say. Redraw with the five scopes or change the caption.

**C4. Items 6, 27. Structure and repetition.** Section 7 (1,105 words) repeats the evidence of Sections 2 to 4 with all its citations; the practical guide sits as an H3 under the counter-position though it follows from Section 6; Chapter 13 and the other written chapters do not number their sections, while this chapter does and cites "Section 7". Replace repeated evidence with pointers; move the guide; follow the book's heading pattern.

**C5. Item 16. Labels for the future.** Table 12.5 EUCS "expected to resume" per the Commission and "will promote the use of open standards" (Section 8) are future statements without one of the three labels; Recommendation 1's *speculation* has a stated basis in one observed step and could read as *expected*. Label each and name its basis.

**C6. Items 11, 27. Table 12.1 and 12.2.** Table title "Systems as units of purchase" includes the Gaudi 3 reference design, which is not for sale; the column "Status on 2026-12-04" holds 2025 events (GB200, Ironwood, Trainium3); Table 12.2 uses six layer labels for "four layers" and puts Triton under Compiler only; Table 12.5 lists Article 23 and Article 43 without text on them.

**C7. Item 27. Artefact and identifiers.** PT-NR-1201 is not among the record types of `docs/EXAMPLE_ORGANISATIONS.md` (HWD, TKL, SRD, AIDR); the appendix sentence "The full manifest ... is in Appendix A" points to `research/appendix_a_12.md`, which should be present in `docs/28_appendix_a_code_examples.md` after integration.

**C8. Items 14, 21. Earlier volumes not used where they bear on the topic.** *AI Governance*, Chapter 7 (procurement, vendor management, open models), *AI Export Control*, Chapter 6 (what is controlled: chips, systems, interconnect, software) and *AI Operations*, Chapter 13 (provider change) are not summarised, though T5 names export controls and the chapter's procurement section would otherwise duplicate Chapter 7 of *AI Governance*. Add a sentence with pointers and cite sources 2, 15 and 10.

**C9. Item 19 (disclosure). Counter-position example.** Anthropic is the main evidence for multi-platform practice while the book's text is written by an AI agent under the author's direction. A one-line statement of the relationship at first use would pre-empt the hostile reading.

**C10. Item 13. Bibliography integrity.** `bibliography_12.md` holds entries not cited in the chapter (1205, 1215) and omits 1243 and 1260; the renumbering step will remove them, but the two uncited ledger rows (12A-11, 12A-19) should be marked unused. Source 2 and source 1289 must exist in `docs/29_references.md` after integration.

**C11. Item 8. Counts at unequal granularity.** "vLLM's home page lists ten platform families and SGLang's README seven" counts the page's own entries at different granularity (Intel Gaudi, XPU and CPU are one entry for vLLM); say they are page entries, not comparable counts.
