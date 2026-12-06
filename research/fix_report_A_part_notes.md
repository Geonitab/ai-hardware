# Fix report A, part notes: thesis verdicts written in Chapter 26 (pass 1, 2026-12-05)

Vocabulary (Chapter 1, "The verdicts"): supported, consistent, open, not tested. Master table: `docs/26_conclusions.md`, Table 26.1; the same words recur in its Answer in brief, register v2, Summary, `docs/part_vii_conclusions.md`, Chapter 1's Answer in brief and Summary, and `docs/images/diagram_26_conclusions.mmd`. Evidence lines are Summary start lines (`docs/NN_*.md:N`) as they stand on fix/A on 2026-12-05 and the cited body lines. "Expected to change" marks cells the lead should recheck once the other fix branches exist.

| Claim | Verdict | Evidence lines it rests on | Expected to change |
|---|---|---|---|
| T0(a) constraint moved toward L2 inside products and for decode | supported (E3, E5; E1 decode) | 04:356 (supported inside the GPU), 05:352 (one product line), 09:290 (supported at small batch, open at long context), 07:245 (one illustration), 03:351 (weaker form), 06:278 (in part) | Only if Chapter 4's clause "where the facility binds" (V1) or Chapter 9's long-context result changes; wording of 04 and 06 may drift |
| T0(a) step to L3; one order at leading deployments | open | 02:457, 03:351, 11:377 (mixed), 13:351 (open), 14:277 (open), 13 MFU 38 to 56 per cent | No |
| T0(b) power rationed at connection in three Nordic systems | supported (E4) | 17:336, 17:340 (Statnett 2026-11-09, Svk 2026-12-03, Energinet 2026-11-30) | Yes if Svk's pause gets a legal form or Chapter 17 relabels it |
| T0(b) L4 and L5 limit capacity at leading deployments | open | 17:336 (delay reports do not identify the layer), 18:251 (consistent, untested), 16:289 (consistent), 20:245, 22:307 | Likely to read "consistent" if Chapters 17, 20, 22 adopt the wording of 16 and 18 |
| T0(c) direction | supported (E1, E5) | 15:449 (3.2 times, 24 to 41 per cent) | No |
| T0(c) size at constant quality | open | 15:449, 10:381 (5.58 times not allocable), 05 (MTIA 2i, E4) | No |
| T0(d) demand | open | 15:449, 18:251, AI Environment ch. 10 | No |
| T1 mechanism | supported (E2) | 02:457, 14:277, 09:290, 24:312 (consistent as screening) | No |
| T1 ranking | open | 04:356, 05:352, 06:278, 07:245, 08:292, 12:292 (AMD one configuration), 13:351, 14:277 | No |
| T2 token ledger is the unit | supported, with limits (E1, E5) | 15:449 (test: 2.3, 4.5, 3.2), 02:457 (25 times bound), 04:356, 05:352, 07:245 (host CPU), 21:323 (with limits); open as to falsifier in 02, 10:381, 14:277; consistent in 24:312, 25:415 | High: V3 settlement. Becomes "consistent" if Chapter 15's single-pair test is judged insufficient or Chapters 4, 5, 21 soften |
| T3 Sweden: connection and construction take years against annual vendor cadence | supported (E4, E5) | 17:336 and 17:286 (4.5 to 7.5, 2.25 to 6.0, 1.5 to 3.4 years), 16 (transformers 2 to 3 years), source 965 "annual rhythm" re-opened | If Chapter 17 changes its ranges |
| T3 European durations elsewhere | open | 18:251, 20:245, 22:307 (split) | No |
| T3 buildings last decades against 5 to 6 years for servers (accounting) | supported (E2) | 21:323, 21:198 (Meta 25 to 30 against 5 to 5.5; citation to source 141 questioned in cross_fix_A.md), 17:286 (six years) | If Chapter 21 changes the citation or drops Meta |
| T3 economic life of accelerators | open | 21:323, 23:395 (weak on both halves), 13:351 (Berzelius) | No |
| T3 site and power before the chip | not tested (speculation) | 17:292 (inference), 24:116 and 24:19 (no documented case), 25:415 (not tested), 20:245 (chip scarcity) | No |
| T3 overall | open | 17:336, 24:312 | Depends on the above |
| T4 reuse lowers district heat production where a network takes it | supported (E4, E5) | 19:349 (Stockholm, arithmetic) | No |
| T4 sink condition | open | 19:349, 22:307, 25:415, 16:289 | No |
| T4 facility's own demand not lowered | consistent (E5) | 19:349 (heat pump 22 to 27 per cent, cooling saving unmeasured), 22:307 | No |
| T5 exposure documented | supported (E3, E4, E5) | 05:352, 11:377, 12:292, 13:351, 20:245, 23:395 | No |
| T5 price of optionality in term | supported (E5) | 21:323 (1.07 to 2.66; 22 to 7 per cent) | No |
| T5 effect on a European buyer | open | 03:351, 04:356, 09:290, 12:292, 22:307, 23:395, 24:312, 25:415; consistent in 08:292, 13:351; untested in 20:245 | Chapters 5 and 21 may restate (V6) |

No observation of Table 1.1 is recorded as met (the earlier "met against the buyer's accounting life" no longer applies once the accounting life is part of the T3 claim).

## Final pass (2026-12-05)
Branches read: fix/A tree (Chapters 2 to 5; origin/fix/A 8411606), origin/fix/B 3e01285 (Chapters 6 to 11), origin/fix/C 9c23526 (Chapters 12, 13, 14, 16), origin/fix/E 91576f3 (Chapters 22 to 25), and the base 940e9d8 for Chapters 15, 17 to 21 (fix/D not yet pushed).
- T2: Chapters 4, 5, 7, 24 and 25 now say "consistent, not tested here"; Chapters 10 and 14 "open until Chapter 15"; only Chapters 15 and 21 say supported. Verdict kept as supported, with limits, resting on Chapter 15's one-pair test and Chapter 21; Table 26.1 "Rests on" updated. Cell to recheck when fix/D lands: if Chapter 15 or 21 weakens, T2 becomes consistent.
- T0(a) toward L2: Chapter 4's "where the facility binds" clause is gone; Chapter 3 says consistent; verdict unchanged.
- T0(b) L4/L5 at leading deployments: Chapters 16 and 18 consistent, 17, 20, 22 open; verdict unchanged (open).
- T3: Chapter 22 now says open (no longer split); Chapters 13 and 23 open; Chapter 16 supports grid-scale equipment only. Chapters 17 and 24 still say "weakened for the building and against the accounting life"; Chapter 26 now says why that does not conflict with the reworded claim. Verdict unchanged.
- T5: Chapter 5 now "supported for financing and volume, open as stated"; verdict unchanged (exposure and term supported, effect open).
- Meta citation (Chapter 21:198, source 141 is Alphabet's 10-K): not fixed in the base. The Meta 10-Q (source 143) does not state the 25 to 30 and 5 to 5.5 year lives in the part read, so the figures are unverified; Chapter 26 no longer repeats them and says "decades" and "about five to six years" (Chapters 17 and 21). The T3 accounting-fact row is the cell most at risk: if Chapter 21 cannot source the building life it becomes consistent.
