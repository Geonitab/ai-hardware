# Critic report, round 4: Chapter 3, From CPU to accelerator

Date: 2026-12-04. Read: `docs/03_from_cpu_to_accelerator.md` (446 lines, post-editor), `research/QUALITY_RUBRIC.md`, `research/_work/critic_03_r3.md`, `research/_work/editor_03.md`, and the relevant parts of `docs/02_foundations.md` (grades E1 to E5, binding constraint, ridge points). I recomputed the ratios I could check (1.7 and 2.5 for V100 to A100; 1.4, 3.2, 2.6, 1.5 for NVIDIA; 107.6 / 47.5 = 2.3). I did not re-open the ledgers or external sources, and did not re-view the PNG; fact-check and integrators own those. Length not raised (6,994 counting citation links; ceiling 7,000).

## Round 3 objections

| # | Status | Location and evidence |
|---|---|---|
| N1 Demand-side "rebound visible" contradicted the paragraph | RESOLVED | "What this means, On the demand shock": "neither shows demand or unit cost falling at constant quality ... the rebound of *AI Environment*, Chapter 10 is not tested here". |
| N2 Summary "explained why specialisation paid" | RESOLVED | Summary paragraph 1: "circuit-level energy figures, from authors who build accelerators, indicate why specialisation could pay; the system-level datum is the first TPU's builder-measured 30 to 80 times". The Answer in brief now reads "circuit-level energies suggest". Proposition 2 carries the same bound. |
| N3 "Memory beside arithmetic" for AlexNet | RESOLVED | Answer in brief, Proposition 4 and Summary now say "AlexNet beside training time and the first TPU beside arithmetic"; the argument table matches. |
| N4 Grade of the two preprints | RESOLVED | Hernandez and Brown "E4 on Chapter 2's rule for reports with no peer-reviewed version found" (Chapter 2, E4 definition, confirmed); Ho et al. "E5 as an estimate". Consistent with Chapter 2. |
| N5 Figure and caption | RESOLVED in text (caption); PARTLY unverifiable here | The caption now says L2 is source-stated, L3 rests on one vendor post, and L1 (where the table marks it (b)), L4 and L5 are the book's reading, and that none is causal. I did not re-view the PNG layout; the layout residue was cosmetic and is not raised again. |
| N6 (a) to (f) | RESOLVED | (a) heading is "Training silicon: TPU v2 and the A100". (b) Proposition 7 says "lithography tools and IP". (c) the YAML window reads "27 July 2026 to 31 January 2027". (d) Horowitz is now reported as access energies, not as "dominated". (e) "the decomposition found" in Scope and Proposition 6. (f) the Esmaeilzadeh label sits on the sentence it supports. |

Round 3 closed: N1 and N2 resolved, N3 to N6 resolved.

## Consistency with Chapter 2 (final)

- Binding constraint: same definition, applied to leading deployments with the proxy disclosed. One sense.
- Ridge point: same definition and same two-operations-per-multiply-accumulate count; 295 and 247 to 315 agree with Chapter 2; the 1,350 against 2,706 convention is stated.
- Grades: peaks E3, quotients E5, vendor status E4, peer-reviewed builder measurement E2 with its limitation, preprints per Chapter 2's E4 rule or E5 estimate. "None is E1" does not conflict with Chapter 2's E1 definition, since no third-party measurement of these generations is in the ledger and the chapter says so.
- Workload classes, usage modes, token ledger (method in Chapter 2, record in Chapter 15), series titles and cross-reference form: consistent. No later volume is referred to.

## New objections

Against rubric sections 1 to 4 I find none that is substantive. I looked for: an unlabelled future statement; an evidence grade above the source; a claim in a section outside the conclusions that states the book's position as a source's; a Summary claim not in the body; a term in two senses; a counter-position left weak; a falsifier that cannot fail; a legal statement not attributed to instrument and article. Each held. The one residue:

**N7. Rubric 7 and 17 (wording).** Location: "The GPU", AlexNet paragraph, first sentence: "AlexNet is the moment the hardware limit became visible." It is the book's interpretation in the body, and "the moment" is a superlative that Proposition 3 ("a hardware event among others") softens. The sentences that follow quote the authors' own limit, so the claim is supported in substance. Fix: "AlexNet is the first row of the ledger in which the authors state a hardware limit." COSMETIC.

## Stop-rule verdict on rubric section 6, criterion (a)

**Criterion (a) is met: the list has no substantive objection.** The only open item (N7) is cosmetic and need not block closing. Criteria (b) fact-check, (c) editor pass, (d) at least three rounds (this is round 4) and (e) checks are outside this report. The chapter meets the rubric at the level of sections 1 to 4, and a fifth critic round would add nothing.
