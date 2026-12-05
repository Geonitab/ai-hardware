# Critic review, Chapters 12 and 13 (round C)

Scope: `docs/12_systems_and_software.md` (12) and `docs/13_training_hardware.md` (13), read against `research/QUALITY_RUBRIC.md`. Substantive objections only, except where marked cosmetic.

Mechanical checks:
- No `TKL-NR-1201` or `HWD-NR-1201` remains under `docs/`. Chapter 12 uses HWD-NR-2501 and TKL-NR-2501, which exist in Chapter 25. Chapter 13 defines HWD-NR-1301.
- Stale copies remain in `research/appendix_a_12.md` lines 12-13 (item 25).
- No "chips replaced in quarters" wording in either chapter. T3 is worded as vendor cadence of about a year (*expected*) against accounting life, as in Chapter 1's reading rule.

## Chapter 12

1. File 12, lines 5-7, rubric 1. The research question asks where the dependence sits and what leaving costs. The "answer in brief" is one block of about 250 words and also covers reference architectures, orchestration, Article 42 and the sovereignty instruments, none of which the question asks. It also anticipates the verdicts on T1 and T5.
   - Fix: cut the answer to the question (where dependence is documented, that no cost is measured, for whom it matters). Move the rest to the Summary.
   - Severity: substantive.

2. File 12, lines 138 and 23-24, proposition 6, rubric 2 and 3. The proposition says an open licence "does not remove its cost". The text says "Optionality has a price that this chapter can describe and cannot quantify", then "No source opened measured any of these costs". The existence of a price rests on one E5 analyst remark about a vLLM fork and on the book's reasoning. Proposition 4 says no switching cost is measured, and this proposition asserts one.
   - Fix: reword to "permits a second path; the cost of keeping it is not measured, and a fork is documented in one analyst's account". Label the cost list as the book's inference.
   - Severity: substantive.

3. File 12, lines 296-298, T1 verdict, rubric 21. T1 is "fit beats rank". The chapter tests only the Chapter 1 falsifier (a match across W1 to W4) and says "open". Its own evidence is rank reversal by workload: the B200 leads on Llama 70B, the MI355X is competitive after TCO on gpt-oss, SGLang FP8 matches, the DeepSeek FP8 case lags. That is the positive evidence for T1, and it is never stated as such, nor weighed against its weakness (one analyst, one vendor, no cost or energy). The chapter reports only that the falsifier is "not met".
   - Fix: add one sentence saying the dated rows are consistent with fit mattering by workload but are not independent evidence for it. Keep the verdict open.
   - Severity: substantive.

4. File 12, lines 87-88 and 205 against File 13, line 13, rubric 23 (term in two senses). E1 means "independent, reproducible measurement" for SemiAnalysis, with the caveat "independence qualified by vendor support". Chapter 13 defines E1 as "published under a stated method and audited by the body that runs the benchmark", and says vendor submitters fail independence. Line 205 of Chapter 12 then grades "a run by the buyer's own staff with the method stated" as E1, while a vendor-staff run is E4. A paid analyst article, an audited vendor submission and a buyer's self-run share one grade with different independence.
   - Fix: pin one E1 definition book-wide (or cite the Chapter 2 definition). Say that the buyer's own run is E1 only where the buyer is independent of every vendor, and keep the "independent measurer" role consistent with that.
   - Severity: substantive.

5. File 12, lines 101, 107 and 20-26 of the proposition list. Proposition 4 and the answer say "none is shown to lack an equivalent on a second platform". But HIPIFY states that libraries with no HIP equivalent "cannot be translated", and the TPU ISA is proprietary. By the chapter's own definition of dependence these are statements that equivalents are absent, only unnamed. The chapter thus treats documented absence as undocumented.
   - Fix: say that a no-equivalent set is asserted by the tool vendor, is unnamed, and is for the buyer to enumerate. This is a measurement gap, not evidence of no dependence.
   - Severity: substantive.

6. File 12, line 142, counter-position, rubric 3. "The vendors track the same upstream (Table 12.2)" is not shown by Table 12.2. The table lists backends, not upstream convergence. Table 12.3 shows an AMD fork of vLLM still in use. The cross-reference supports the opposite point.
   - Fix: delete the sentence or cite a source that shows upstream tracking.
   - Severity: substantive.

7. File 12, lines 142-146, counter-position, rubric 3. The "stronger part" (the API buyer never meets the tiers) is conceded without a limit. API buyers still bear portability of the model, prompt and safety behaviour, and the exit terms of the API provider. The chapter does list these in the Mode table ("portability of prompts and data") but not in the counter-position verdict.
   - Fix: add one sentence on residual lock-in at the API tier (model and data), and a pointer to the Mode table.
   - Severity: substantive, small.

8. File 12, lines 50 and 189, T3 input, rubric 20 to 22. The only T3 input is that the SU facility figure rose from 1.2 MW to about 2 MW per SU between two NVIDIA documents. That is a rise in required power per generation, not a measure of building time against chip cadence. The chapter admits boundaries differ, yet the Summary line 294 states "the requirement is higher in the later document" as the input. Point 2 of "What this means" adds a *speculation* that the next generation will again raise the envelope, resting on two points.
   - Fix: say once that this is not evidence on lead times at all. Remove the *speculation* sentence or ground it with the two-point caveat already present, rather than as a recommendation.
   - Severity: substantive, small.

9. File 12, lines 48 and 129 (cosmetic). "N+N redundancy" for four shelves with three needed is N+1 by count.
   - Fix: quote NVIDIA's wording exactly and note the arithmetic, or drop the redundancy label.
   - Severity: cosmetic.

10. File 12, line 142, Anthropic disclosure and rubric 14 and 8. The chapter relies on one Anthropic statement for "three chip platforms" and then discounts it. That is honest, but the sentence "Anthropic also develops the model family used to draft this book" belongs in the author's note, not in an argument about vendor lock-in.
    - Fix: move the disclosure to the front matter or the method note.
    - Severity: cosmetic.

11. File 12, lines 168-176, Article 42 and the Data Act, rubric 18. The legal readings are careful. Two gaps remain. (a) "In the book's inference" appears at line 172, but the Summary (line 300) states the 3(a)/paragraph-6 reading as a plain fact of the Directive. (b) The Data Act switching rules are presented as a remedy for lock-in, yet the chapter itself says they do not make the software portable and do not obviously reach bare-metal GPU rental. The Summary line 300 omits both limits.
    - Fix: carry both limits into the Summary sentence.
    - Severity: substantive, small.

12. File 12, lines 203-220, practical guide, rubric 4 and 8. Thresholds (viable 0.70, equivalent 0.90, cost 1.25, quality drop 0.01, exit 48 h) are declared "defaults ... none comes from a source". That is honest. But the YAML stores them as `fail_if` conditions with no sensitivity note, and "equivalent_min: 0.90" collides with the chapter's own finding (28% to 38% software swings in under six months) that a 10% band is smaller than software-year variation.
    - Fix: add a line to "Defaults" saying the tolerance bands are smaller than the documented drift, so the report must pin versions and dates, and that a failed threshold on one date is not a ranking.
    - Severity: substantive, small.

## Chapter 13

13. File 13, lines 5-7, rubric 1. The research question is a four-part compound (demands, utilisation, comparability, European decision). Rubric item 1 asks for one question. The "answer in brief" then says T0 and T1 are open and T3 "has no evidence here". A single question the evidence can answer is missing.
    - Fix: narrow to "What can be computed in advance about a training run, and what of the observed use and loss can be compared?" Move the European sub-question to its own heading.
    - Severity: substantive.

14. File 13, line 3, rubric 8 and 17. The opening asserts as fact the T3 premises: "grid connection and construction take years and the buildings last decades", "vendors release a new generation about once a year (*expected*)", "buyers keep accelerators for about five to six years". None is cited in the chapter and none is tested by it. The *expected* label has no named basis. Chapter 1 lists chapters 12, 16, 17, 18, 21, 22 and 23 for T3 (not 13), and lists T1 as 4 to 8, 12 and 14 (not 13).
    - Fix: either point to Chapters 16 and 17 for the premises and cite the basis for the label, or remove the T3 and T1 claims from this chapter's "tests" sentence. Align with the Chapter 1 table.
    - Severity: substantive.

15. File 13, lines 18, 77 and 353, proposition 2, rubric 4 and 10. "Large runs report 38% to 56% MFU". The top of the range (56.3% Korthikanti; 52% Megatron 1T) comes from vendor-run throughput benchmarks and a time estimate, not completed runs, as the table itself notes. For completed runs the table shows 38% to 55.2% (MegaScale, a production-scale run but not a run average), 41% to 47% elsewhere. A hostile reader would say the headline range is inflated at the top and lower in practice.
    - Fix: state "completed runs: 38% to about 47%; vendor-run benchmarks up to 56%" in the proposition, Answer and Summary.
    - Severity: substantive.

16. File 13, line 81, rubric 26. The 342 TFLOP/s average (30.84M GPU-hours) against the paper's 380 to 430 is called an unexplained gap. An obvious partial explanation is in the same chapter: Meta's effective training time was above 90%, and 380 to 430 times 0.9 is 342 to 387. The model-card hours may also include long-context and annealing stages, whereas 3.8e25 FLOP is by 6ND on 15.6T tokens. Calling it unexplained invites a reader to distrust the card.
    - Fix: say that effective time and hour definition plausibly explain most of it, and mark the residual as unverified.
    - Severity: substantive, small.

17. File 13, lines 81 and 355, T0 verdict, rubric 21 and 22. "The one supported observation: runs reach 38% to 56% of peak, so peak arithmetic alone is not what they achieve." This is close to a truism, and it is not evidence for or against T0 as stated (the binding constraint moves from arithmetic to memory, fabric, building, power). The table also shows MFU falling from PaLM (46%) to Llama 3 (38% to 43%) as peak FLOP/s per chip grew, which is the most T0-relevant pattern in the chapter, and it is not drawn (nor refused with a reason). The Summary then lists building and power on E5 estimates and "one developer statement" without a counter.
    - Fix: either state the PaLM-to-Llama 3 pattern and say why it does not count (different precision, hardware, denominator), or say plainly that the chapter supplies no test of T0. Keep "open".
    - Severity: substantive.

18. File 13, lines 168-173, worked example, rubric 25 and 26. Three problems.
    - (a) Line 170 says the GB200 rack figure includes Grace CPUs "that the node figure excludes". The DGX H100 node maximum of 10.2 kW covers the whole node, including its host CPUs, memory, NICs and fans, so the stated bias is probably wrong for the CPU part (the switch-fabric part is correct).
    - (b) Line 173 calls both pairs "like-for-like" while the table says "direction unknown" and different boundaries. They are not like for like.
    - (c) The Summary (line 353) reports 1.3 to 1.6, but the chapter's own sensitivity gives 1.72 to 2.25, so the headline range understates the span.
    - Fix: correct (a), drop "like-for-like", and state 1.3 to 2.2 (or say that the range is a bracket of boundary choices, not an estimate) in the Summary.
    - Severity: substantive.

19. File 13, line 126, rubric 26 (cosmetic to small). "Ratios across rounds (2.80, 3.68, 4.61)" are not traceable. They mix baselines: 237.61/84.94 = 2.80 and 237.61/64.61 = 3.68 use the H200 time, while 269.12/58.34 = 4.61 uses the H100 time.
    - Fix: label each ratio with its numerator and denominator rows, or delete.
    - Severity: cosmetic, borderline substantive since it is an untraceable figure.

20. File 13, lines 196-202, counter-position, rubric 3 and 4. Proposition 6 says the share claim "holds for the fleets measured". The measured shares are Google: training two fifths of ML energy (40%), Meta: training 20% plus experimentation 10% of AI power capacity. Neither is "small". The Google and Meta data concern pre-LLM recommendation and search, as the chapter notes. The conclusion "for an organisation that does not release a model the counter-position holds" is true by definition (no training) and no measured evidence is cited. The Mode 4 sentence "small beside serving" rests on an assumption (HWD-NR-1301).
    - Fix: state the shares as measured (20% to 40% training), say they predate LLM serving, and drop or mark the non-developer clause as the book's reasoning, not a finding.
    - Severity: substantive.

21. File 13, lines 85 and 100 (propositions 3 and 4), rubric 4 and 16. The 30 s checkpoint figure is derived from M = 3.1 h (the Llama 3 average over a 54-day snapshot), an assumed 5-minute restart, exponential failures and Meta's "effective time" being defined as the model defines it. Proposition 3 and the "What this means" point 3 state "about 30 seconds or less" with only "(E5)". The qualifier "if Meta's metric is defined like this model's" appears only in line 100. For a buyer's specification clause this is the most-quoted number in the chapter.
    - Fix: carry "5-minute restart, M of 3.1 h, exponential failures" into proposition 3 and recommendation 3, and state that Meta already exceeded 90% with an undisclosed cost.
    - Severity: substantive.

22. File 13, lines 208-210 and 287, AI Act, rubric 18. The chapter reads paragraph 129 literally ("total number of model parameters") and says the guidelines "leave the method open for a mixture of experts". The literal text points to total parameters and the chapter's own reading presents activated parameters as equally plausible. That is balanced, but the practical guide (line 287) tells a team to treat a run as "potentially across the line" without saying that the literal reading favours total parameters and so the conservative reading is the literal one.
    - Fix: say that the literal text favours total parameters, and that a provider relying on activated parameters should keep the reasoning for the AI Office.
    - Severity: substantive, small.

23. File 13, lines 288-290 (practical guide, step 3), rubric 18. "If the methods differ by more than 30%, an input is wrong." The 30% in the guidelines is an overall error margin of an estimate, not a consistency test between two methods. This turns a tolerance into a rule of the book's own without saying so.
    - Fix: label it "the book's check, borrowing the guidelines' margin".
    - Severity: substantive, small.

24. File 13, lines 255, 346-349 and Chapter 12 line 288, Nordvik and Hansa consistency, rubric 27 (F7 in `research/_C_agent_brief.md`). Chapter 13 mints a second Nordvik record (HWD-NR-1301) beside HWD-NR-2501 and TKL-NR-2501, which are meant to be the single demand and ledger record, and says Nordvik "uses a national or EuroHPC allocation" although the profile says it runs on a regional platform and public cloud contract, and the chapter itself says eligibility is unsettled. The Hansa 512 H100 fact matches the profile (illustrative assumption), but line 349 words it "the profile gives", while the profile marks it as added by Chapters 13, 22 and 25.
    - Fix: rename the record as a training-run plan (not a second demand profile), reference HWD-NR-2501 for the demand, drop the allocation claim or mark it as a question, and reword line 349.
    - Severity: substantive, small.

25. Research folder, `research/appendix_a_12.md` lines 12-13, leftover. The appendix draft still has `hardware_demand_profile: HWD-NR-1201` and `token_ledger_target: TKL-NR-1201`. Chapter 12 says its reduced manifest is "a strict subset of the full one in Appendix A".
    - Fix: update the draft to HWD-NR-2501 and TKL-NR-2501 before it is integrated.
    - Severity: substantive for integration, outside `docs/`.

## Not objected to

- T3 wording in both chapters is consistent with Chapter 1's reading rule.
- Arithmetic spot-checked and reproduced:
  - 6ND for Llama 3 405B and for DeepSeek-V3.
  - The sizing table.
  - The chip-hour and days table (Berzelius 1,236 days against 1,233 stated, immaterial).
  - The MareNostrum 5 allocation (6.6e24).
  - The checkpoint first-order row for M = 1.8 h.
  - The HWD-NR-1301 YAML values.
- Chapter 12's SU arithmetic is correct (150 kW and 250 kW per rack; 440 kW and 330 kW for the shelves).
- Data Act: 12 January 2027 is 39 days after 2026-12-04, as stated.
