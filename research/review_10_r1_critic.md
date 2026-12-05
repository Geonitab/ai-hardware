# Critic review, Chapter 10, round 1

Chapter: `docs/10_numerical_formats.md` (branch chapters/10-numerical-formats). Date: 2026-12-04. Judged against `research/QUALITY_RUBRIC.md` (30 items), `research/WRITING_PLAN.md` sections 0 to 2.1, and the ledger, bibliography, open-issue and proposition files for Chapter 10. The chapter was not edited. Arithmetic in Tables 10.3 and 10.4, the 54 per cent figure, the 6.3 against 3.2 ratio, the 195 to 350 times ratio and the Trainium2 ratios were recomputed and agree with the text.

Method: I read the chapter in full, then each section as a chip vendor's rival, a quantisation researcher, a procurement lawyer and a data-centre operator. `bookengine` is not installed in this session, so `fetch_eu_law` was not run; legal points are flagged "verify" where they depend on article text I could not open.

Summary: 22 SUBSTANTIVE, 11 COSMETIC (33 objections).

## A. Argument: does each proposition follow from its evidence

**1. SUBSTANTIVE. Rubric 2, 21. Summary, paragraph 2, "T1, that fit beats rank, is supported with a qualification."**
Nothing in the chapter shows a ranking changing with precision. Table 10.3 ranks B200 above H200 above H100 at every precision. The one rank reversal that the table does contain, H100 at INT4 (92.8 tok/s) above H200 at FP8 (68.6) and B200 at BF16 (57.1), is never drawn, and if drawn it compares unequal quality, so it is not like with like. The Summary verdict therefore rests on a step the text does not take.
Resolve: either draw the reversal and state that it holds only at unequal, untested quality, or downgrade the verdict to "open" or "weakened" and say what a test of T1 would need (two chips whose order changes at equal measured quality).

**2. SUBSTANTIVE. Rubric 21, 22. Summary, paragraph 1, "T2 ... is supported."**
T2's disconfirming observation (Chapter 1 and WRITING_PLAN 0.1) is "evidence that peak figures predict token cost as well as the ledger does". The chapter never compares the predictive power of a peak with that of a ledger entry. It shows that precision confounds comparisons (6.3 against 3.2; the undecomposed 5.58-fold gain). That supports "precision must be a stated term", which is a premise of T2, not a test of it.
Resolve: say "supported as to the precision term; the predictive comparison is open and belongs to Chapter 15".

**3. SUBSTANTIVE. Rubric 2, 4, 25. P2, "Worked example" and "The ceiling is not a prediction."**
P2 says precision pays "mainly through bytes" in decode, but the only evidence is a batch-1 weights-only ceiling. A data-centre operator runs continuous batching, and the ledger is per accelerator and per rack, not per stream. The chapter's own measurement shows the ceiling failing at batch 64 ("the per-stream formula no longer holds") and then stops. The pathway that matters at production batch is capacity: fewer weight bytes leave more memory for KV cache, so more concurrent sequences. The "spare GB" columns hint at it but no concurrency or throughput is derived.
The ledger already holds a measured FP8-against-BF16 comparison that the chapter does not use: C10-D24 and C10-D25 give BF16 dense 136 tok/s at batch 1 and 6,424 at batch 64, against FP8 198 and 8,556. That is 1.46 times and 1.33 times against a bytes ceiling of 2.0, on the same H100 and engine.
Resolve: state the batch-1 scope in the proposition; add the measured ratios (E5) next to the ceiling ratio; add one line deriving sequences per GPU from spare memory; or weaken "mainly" to "at batch 1".

**4. SUBSTANTIVE. Rubric 2, 8. Answer in brief and P2 "Reading": "through native matrix rates in W2 Prefill" and "It enters W2 Prefill, where batches are large."**
Half of the answer in brief (precision acts through native rates in prefill) has no proposition, no cited source and no ledger row. The only prefill measurement is Qin's sparsity result. The only utilisation evidence (38 to 43 per cent MFU at BF16) cuts against reading peak ratios as prefill gains. A vendor's rival would say prefill gains from FP8 are well below the peak ratio because attention, normalisation, quantise and dequantise steps do not speed up.
Resolve: cite a prefill measurement of FP8 against BF16 (the Qin Table 5 row gives dense FP8 prefill 58.9k tok/s; a BF16 dense prefill row, if present, gives the ratio), or rewrite the answer in brief to say that the prefill effect is a peak-rate property that this chapter did not measure. The diagram box "W2 Prefill: limited by operations" asserts the same unproven mapping.

**5. SUBSTANTIVE. Rubric 4, 8. P4, "The aggregate picture", first paragraph (and proposition P4, "near lossless in most tested settings").**
"FP8 W8A8 effectively lossless" and "4-bit weight-only competitive" rest on one family (Llama 3.1, instruct models, BF16 baseline, 2024 vintage) with tuned recipes from authors at Red Hat AI, which sells quantised models (ledger C10-C20 limitation). That limitation is in the ledger and absent from the chapter. The chapter also carries Kumar et al. (post-training loss grows with pretraining tokens, "dominant below 5 bits") but never connects it to the fact that Llama 3.x and its successors are exactly the heavily over-trained models the fit warns about; a quantisation researcher would raise this first.
The chapter also omits the limits recorded in C10-C22 and C10-C23: Arena-Hard intervals overlap across all configurations, AIME24 intervals (+/- 6 to 9 points) exceed the 3-point gap, and GPQA and MuSR are near random. Kurtic's own reasoning table gives 97.2 per cent for W4A16 on R1-distill 8B, which sits awkwardly beside "about 1 per cent or less" from Liu et al.
Resolve: carry the family, recipe, authorship and interval limits into the paragraph; state that "near lossless" means "within the tested family under tuned recipes"; put the 97.2 per cent beside the 1 per cent.

**6. SUBSTANTIVE. Rubric 3, 4, 8. Table 10.4 and P7 ("kv_cache" as a ledger term), P4.**
KV-cache format is made a separate ledger term and Table 10.4 and the Nordvik record bank the FP8 KV benefit (52.5 against 42.5 tok/s at 131,072 tokens). P4 contains no quality evidence for KV-cache quantisation at FP8 or lower. Liu's W4A4KV4 conflates weights, activations and cache, and Mekala's long-context result is for 4-bit schemes, not shown to be KV-specific. A hostile reader will say the chapter prices the benefit of KV quantisation and not its cost.
Resolve: add KV-specific quality evidence (a ledger row from a KV-quantisation paper, primary source verified) or state that none was found and that Table 10.4's FP8 column is a capacity calculation with untested quality.

**7. SUBSTANTIVE. Rubric 3, 4, 9, 23. P3, opening sentence and Answer in brief / Summary, "No independent energy figure exists for FP8 or FP4."**
The body claim is narrower: no independent energy per operation for FP8, FP6 or FP4. The Answer in brief and Summary drop "per operation" and read as "no independent energy evidence at all". Audited MLPerf Inference Power results, and continuous benchmark projects that report measured energy per token at FP8, exist as a class and the search for them is not recorded in the ledger or open issues (grep found no row). They do not isolate precision, which is the chapter's real point, but the unqualified sentence is stronger than the evidence searched.
P3's framing ("the claim usually made is that halving the bits halves the energy of a token or better") is unattributed. The nearest sourced claim is NVIDIA's bundled 25 and 50 times. The best form of the opposing view (physical scaling of multiplier energy with mantissa width, which the chapter's own 18.5 and 3.0 ratios support) is not stated.
Resolve: restore "per operation" in the Answer in brief and Summary; record the search for system-level energy-per-token measurements and either cite one (with its boundary) or say none isolates precision; attribute the "usual claim" or state it as the book's paraphrase of the vendor claim; state the arithmetic-scaling case at its best before qualifying it.

**8. SUBSTANTIVE. Rubric 4, 6, 25. P3, third limit, "data movement dominates under these figures".**
The 195 to 350 times ratio mixes an I/O-only HBM2 figure with an arithmetic-only 7 nm figure (the chapter says so), assumes no on-chip reuse, and is then used to conclude that "the benefit of narrower arithmetic is second-order". Table 10.5 itself reports Dally et al.: 77 and 87 per cent of tensor-instruction energy is arithmetic. That ledger limitation (C10-A65, "operand fetch is not everything") is not carried into the text, so the conclusion is drawn against evidence the chapter holds. Large batch is asserted ("the book's reading") with no source.
Resolve: set the Dally figures beside the ratio in the prose and say the two bound the answer; label the statement for large batch as the book's inference with its basis, or cite one.

**9. SUBSTANTIVE. Rubric 3, 9, 17. P5, first and second paragraphs; proposition P5 "measured end-to-end gains are modest".**
The evidence for "a smaller lever" is one single-author E5 preprint on one H100 (different checkpoint for the sparse model), one peer-reviewed paper on an A6000 (not a data-centre GPU), the vendor's own "nearly 2 times" on large GEMMs, and a relayed statement about vLLM. The Qin numbers (prefill +27 per cent, decode +16 to +18 per cent, weights -28 per cent in bytes at FP8) are not "modest" to a vendor's rival or an operator; "modest" is judged against the datasheet's 2 times, which the chapter does not say. The best case for sparsity (capacity gain, retrained 2:4 models, large-GEMM prefill) is mentioned but not stated as a position.
Resolve: say "below the datasheet's factor of 2" and give the numbers; state the pro-sparsity case at its best (capacity and prefill gains, retraining closing the perplexity gap) and answer it; label the proposition's strength by grade (E5 and E2 only, no E1), which the Summary does but the proposition text does not.

**10. SUBSTANTIVE. Rubric 17. P5, last sentence, "the dense column at the lowest precision the chip supports is the safer basis ... (the book's conclusion)."**
A planning recommendation resting on E5 evidence appears outside a conclusions section. The label "(the book's conclusion)" does not move it. Other in-section inferences ("the book's reading") are labelled and shorter, and are not itemised here, but this one directs a buyer.
Resolve: move it to "What this means for the token ledger", or restate it as an observation ("a datasheet sparse figure was not realised in the one end-to-end measurement found").

**11. SUBSTANTIVE. Rubric 12, 10. P5, third paragraph, vLLM sentence.**
The merge date and the stated reason rest on text relayed by a fetch tool; the page returned HTTP 403 and was not byte-checked (ledger C10-D28, open issue). The chapter prints that tooling detail in the prose ("relayed by a fetch tool because the page could not be downloaded directly"), which is a process note and not an argument. Rubric 12 allows an unverifiable item only if it is removed or recorded in open issues.
Resolve: re-fetch through a route that works (the GitHub API, or the git history) and quote exactly, or remove the sentence and keep the row in `open_issues_10.md`. If kept, say "a maintainer statement as relayed" without naming the tool.

## B. Hardware facts, like with like, peak against sustained

**12. SUBSTANTIVE. Rubric 23, 25. Table 10.2, Rubin row, FP8 : BF16 "4.4".**
The cell divides the "FP8/FP6 Training" row (17.5 PFLOPS) by the "FP16/BF16" row (4 PFLOPS), both footnoted dense, and the open-issue file says the page does not state whether the training row is the right comparator for inference. The result (4.4) contradicts the chapter's own "doubling" framing and is not discussed anywhere; the text lists the doubling chips and silently omits Rubin. Either it is an artefact of mixing rows (then it is not like with like), or it is a real finding (then it needs a paragraph).
Resolve: re-read the page and state which rows are compared; discuss the 4.4 or replace the cell with "not comparable (rows differ)".

**13. SUBSTANTIVE. Rubric 25. Table 10.2, TPU v5p, v6e rows and P1 observation 1.**
The ratio "1.0" for v5p is the emulated rate, because Google states FP8 is emulated on v4 and v5p. That is a chip with no native FP8, not a chip whose FP8 runs at the BF16 rate. For v6e the source does not say whether FP8 is native (ledger B28). Counting these rows as exceptions to "doubling" inflates the evidence for "not a law". The genuine exceptions are Gaudi 3 and Trainium3 (the latter only for 4-bit). A rival would say the exception count is rhetorical. Trainium2 at 1.95 is a doubling chip that the prose omits from its list.
Resolve: show "emulated" or "not native" for v5p and "not stated" for v6e instead of 1.0; list Trainium2 among the doubling chips; restate the exceptions as Gaudi 3 and Trainium3.

**14. SUBSTANTIVE. Rubric 8, 12. P1, "reallocate silicon" paragraph, sentence on INT4.**
The statement that "the H100, H200, Blackwell and Rubin tables read for this chapter list none" is cited to [1032, NVIDIA, 2020], the A100 datasheet, which cannot show the absence of rows in later tables. The ledger (B04) says the same and adds that the Hopper and Blackwell white papers were not read for INT4.
Resolve: cite the product pages actually read (1026, 1036, 1027, 1041) for the absence, and say the architecture white papers were not opened.

**15. SUBSTANTIVE. Rubric 6. P2, KV-cache subsection, Table 10.4, the sentence "At 131,072 tokens one BF16 sequence takes 42.9 GB ...", and the roofline paragraph.**
The chapter says "Chapter 9 develops KV-cache sizing. This chapter only follows how precision changes it", then supplies the formula, the per-token bytes, three context lengths, a table, a capacity count and a fit statement. That is Chapter 9's home brief ("the KV cache and long-context cost with a worked sizing"). The opening of P2 also restates the roofline model, whose home is Chapter 2.
Resolve: keep one sentence of formula with a pointer, and the single precision effect (BF16 against FP8 cache at one context); move Table 10.4 and the capacity counts to Chapter 9 or cut them. Replace the roofline paragraph with a pointer to Chapter 2 and keep only the batch-size boundary from Pope et al.

**16. SUBSTANTIVE. Rubric 8, 12. P2, first paragraph: Williams et al. (1080) and Pope et al. (1081).**
Both are used for load-bearing statements and have no ledger row (the writer's open issue 1 says so). The Pope boundary ("2,048 or more tokens with a batch of 512 or more") defines where the chapter's own ceiling stops applying.
Resolve: add C10-D53 and C10-D54 with quotation, retrieval date and grade, as the writer requests.

**17. COSMETIC. Rubric 6, 28. Table 10.2, availability column.**
Availability dates for V100, A100, H200 and others belong to the per-chip tables of Chapters 4 to 6; the chapter says it does not repeat them and then repeats a dated column with "date not found" cells. The column does not serve the precision argument.
Resolve: drop the column, or reduce it to "shipping on 2026-12-04: yes or no" with a pointer.

**18. COSMETIC. Rubric 6. "Low-precision training in brief".**
Chapter 13 owns training. The DeepSeek accumulation figures (14 bits retained, 2 per cent error, promotion every 128 products) are a precision-hardware fact that does sit here, but the paragraph also restates NVIDIA's 12B run (already in P4) and the MXFP4 recipe. Tighten to the accumulator finding and a pointer. Note that the 0.25 per cent loss claim excludes the 671B model, which the chapter states.

**19. COSMETIC. Rubric 25, 26. Tables 10.3 and 10.4 captions.**
Both tables are derived from E3 peaks. The captions say "upper bounds ... not measurements" but give no grade. State "derived (E5 by the book's rule), inputs E3 and one assumed bit-width convention". The INT4 row assumes one 16-bit scale per group of 128 with no zero-point; the AWQ and GPTQ implementations cited store a zero-point as well, so 4.125 is a lower bound (about 4.16 with a 4-bit zero-point). Say so, since the Nordvik record carries 4.125.

**20. COSMETIC. Rubric 25. P1, "Headline figures" paragraph, "not the dense 989".**
The H100 dense BF16 989 is derived from the half convention (ledger B07) and not printed on the page cited. The text says "(derived)" only after 3.2. Say once that 989 is the book's arithmetic from NVIDIA's own half convention and that the H100 white paper, not read, prints it.

## C. The AI Act and law

**21. SUBSTANTIVE. Rubric 12, 17, 18. P6, "What the AI Act says and does not say", first paragraph.**
Asked: is "the Act has no precision vocabulary" supported as a statement about the text, and labelled as the book's reading?
It is a finding about the text, so it should be stated as a method result, not as a "reading": the sentence "That is the book's reading, and the search is to be repeated against the live text before publication" mixes the two and leaves a pre-publication to-do inside the manuscript. The search was not run with `fetch_eu_law` (open issue 2), and the chapter does not say what was searched (operative text, recitals, annexes), which terms, or by what tool. The sentence "The Act therefore requires nothing about the format of the hardware or of the served model" is a non sequitur: Article 15 requires accuracy and robustness whatever the format; absence of vocabulary shows only that the requirement is not expressed in terms of format. Also verify that "precision" occurs only in Article 3(67); I could not run the check.
Resolve: run `bookengine run fetch_eu_law get ai_act` and the term search, record scope and terms in the text in one sentence, delete the "to be repeated" sentence, and rewrite the "therefore" as "contains no requirement expressed in terms of numerical format; the accuracy and robustness requirements apply whatever the format".

**22. SUBSTANTIVE. Rubric 18. P6, second and third paragraphs.**
A procurement lawyer's first question is missing: when a serving-precision change is a substantial modification. Verify and consider Article 3(23) (definition of substantial modification), Article 25 (when a deployer or distributor becomes a provider), Article 43(4) (new conformity assessment after substantial modification), Article 17 (quality management, including change management), Article 9 (risk management) and Article 72 (post-market monitoring), and for the deployer Article 26. The chapter says the metrics "need re-measuring" and attaches this to Articles 11, 13 and 15 and Annex IV only.
Scope is also missing. Articles 13 and 15 apply to high-risk AI systems, whose application dates the chapter gives; most of the Mode 0 to 3 uses in Table 10.7 are not high-risk, and the chapter never says which of the Nordvik and Hansa assistants would be. The Hansa profile places life and health pricing under Annex III point 5(c). The role split is blurred: Article 15(3) declarations are a provider's duty, yet the practical guide assigns the check to "the compliance officer" of whichever organisation changes the precision. The practical guide's default, that a deployer re-runs the test, needs the provider and deployer roles stated.
Resolve: add one paragraph on substantial modification and the provider and deployer split (verified through Cellar), say which systems in the two examples are high-risk or not, and keep "not legal advice".

**23. COSMETIC. Rubric 16. P6, "Dates and standards", prEN 18229-2 sentence: "its adoption is *expected* but not decided".**
The basis for "expected" is a national publisher's sales listing with a planned date. The rubric's *expected* needs a stated trend or a decided instrument. Either name the basis explicitly (a planned publication date in a listing, not a CEN schedule) or label it *speculation*. Same for the 2027 P3109 statement, which the chapter already bases on an author statement and so handles correctly.

## D. Quality evidence, counter-position

**24. SUBSTANTIVE. Rubric 23, 25. Summary, paragraph 3: "from an 11.8 per cent loss for plain MXFP4 on one reasoning model to about 1 per cent in NVIDIA's own, vendor-reported recipe."**
The two ends are not the same quantity. Liu's figure is a drop in an average score over five reasoning benchmarks for W4A4KV4 with a 4-bit cache on a 32B distilled model, tabulated in points (ledger C10-C28); NVIDIA's is a relative degradation on the vendor's chosen benchmarks for W4A4-class NVFP4 post-training quantisation of DeepSeek-R1-0528, with no 4-bit cache. Different model, benchmarks, unit and cache format. Presenting them as a range of one effect is a like-with-like failure in the Summary.
Resolve: drop the juxtaposition or state the differences in the Summary sentence.

**25. SUBSTANTIVE. Rubric 3. P4, "The counter-position: low precision cheats the benchmark", final paragraph.**
The counter-position is stated well (Meta's corrupted responses, flips, language and long-context losses, the permissive MLPerf closed division). The answer then reframes "cheats" as "the average hides" and concedes it. Two weaknesses. First, "No row reports a submission that gamed a gate" is a statement about the research, not about the world: audits cover at most two submissions per round and the audit-guidelines document was not opened (ledger C10-C55 says the book should not claim no cheating occurs). Second, the opposing case for sampled-generation noise (+/- 3 per cent on one workload) is for a different workload (RAG, GPT-OSS-120B) than the 99 per cent gates; the chapter says "one MLPerf workload" but then sets it against "a 1 per cent tolerance" in general.
Resolve: rephrase to "this chapter found no report of ...; audit coverage is two submissions a round and the audit guidelines were not read"; state in the sentence that the +/- 3 per cent applies to the RAG workload and is a warning about the method, not a measurement of the other gates.

**26. COSMETIC. Rubric 10. Table 10.6, AWQ "Limit" cell: "a later study finds a GPTQ variant better on real tasks".**
Uncited inside a table. Cite the study (it appears to be 1068) or delete.

## E. The ledger term, the practical guide and the examples

**27. SUBSTANTIVE. Rubric 26, 27. P6 practical guide, step 5 and the tolerance defaults (also Nordvik and Hansa fragments).**
The guide says a 200-item slice with a 5 per cent flip rate has a standard error of 1.5 points and "cannot resolve differences smaller than about 3 points". Its own defaults then set the slice score tolerance at 0.03 (Nordvik and listing 10.2) and 0.02 (Hansa) with 200 items per slice. The Hansa tolerance is inside the noise and the Nordvik one is at its edge. Comparing a delta with a tolerance without a confidence bound will pass or fail by chance. With five or more slices there is also a multiple-comparison problem, and three repeats on sampled generation are too few for the plus or minus 3 per cent the chapter itself cites.
Resolve: state the decision rule as an upper confidence bound on degradation against the tolerance, size the slices from it (a paired test on flips gives a smaller error than the unpaired figure used), and either raise the item counts or widen the illustrative tolerances so the examples are consistent with the guide.

**28. SUBSTANTIVE. Rubric 2, 26. "What this means for the token ledger" (P7): "Each carries its effective bits including scales."**
Effective bits per element at tensor level is not what the evidence supports as the ledger quantity. NVIDIA's recipe keeps about 16 per cent of linear layers in BF16 and embeddings, head, normalisation and attention in higher precision (C10-A39, A40); the chapter's own worked example keeps embeddings at the stated precision as "a simplification". The Nordvik and Hansa fragments record 4.125 and 4.5 effective bits and omit `kept_higher`, so two entries with the same "effective bits" can differ in model bytes and quality by a wide margin.
Resolve: define the ledger term as model-level bytes (or average bits over all parameters) plus the list of tensors kept higher, and add `kept_higher` to both fragments.

**29. COSMETIC. Rubric 21, 22. P7 vocabulary against Chapter 2.**
P7 extends Chapter 2's definition of the precision term (three format terms, sparsity convention, quality delta). Say so explicitly and flag that Chapters 2 and 15 must adopt it, so the term is not used in two senses.

**30. COSMETIC. Rubric 27. Table 10.7, Mode 1 row, "hosted-service precision changes announced or not".**
Implies that hosted providers change precision silently; no ledger row supports it. Rephrase as a contract question ("require notice of any change") or cite.

## F. Labels, form, length, diagram

**31. COSMETIC. Rubric 28. Length.**
The chapter's prose, with tables, code and captions excluded, is roughly 6,500 to 7,000 words, at the 7,000 ceiling; the rubric's bar is "not a mass of text". Seven tables, a Python listing and three YAML blocks sit on top. Objections 15, 17 and 18 would reclaim about 600 to 900 words, and "delete before adding" applies before objections 3 to 6 and 22 are answered.

**32. COSMETIC. Rubric 30. Figure 10.1 (`docs/images/diagram_10_numerical_formats.mmd`).**
The `.mmd` has 8 boxes, labels within limits. It adds little: the propositions list says the same, and the three-way split is the text of the caption. Its W2 and W3 boxes ("limited by operations", "limited by bytes") assert the mapping that objections 3 and 4 dispute and omit the chapter's own caveat that at long context the cache dominates. The rendered `docs/images/diagram_10_numerical_formats.png` is not in the repository (the `.mmd` only), so the image link in line 9 is broken until the lead renders it. A diagram that earned its place would show the three levers against the three ledger terms with one number each (for example the 1.78 factor, the 4.5 effective bits, the 11.8 against 1 spread).

**33. COSMETIC. Rubric 29, 24. Wording.**
No em-dashes were found (searched the file). British English, sentence case and dates are in order. Small points: "the recipe decides" (P4, "For 4-bit weights and activations the recipe decides") gives a recipe a decision it does not make; use "determines". "The Act therefore requires nothing" (see 21). "Rubin breaks the rule" is idiom; use "does not follow the rule". The Sources list entry 49 (AWQ) duplicates 20 under two source numbers (open issue 3 of the writer); the renumbering step must merge them before the merge to main.

## Not found, for the record

- No anthropomorphism of models was found beyond item 33.
- No later volume of the series is referred to; earlier volumes are cited in the required form.
- Future statements checked: the P3109 2027 date, the MI455X 2H 2026 statement, the Omnibus application dates, EN 18286 (observable) are labelled; prEN 18229-2 is the weak one (item 23).
- Counter-positions for P1 (vendor's footnotes), P2 (Pope boundary) and P4 are stated; P3 (item 7), P5 (item 9) and P6 (item 22) are the thin ones.
- Peak against sustained is handled well in P1 (MFU, 54 per cent); the gap is in P2 (items 3, 4).
