# Critic report, Chapter 18, round 4 (closing)

As of 2026-12-04. Chapter `docs/18_energy_supply.md` (not edited), read in full with `critic_18_r3.md` and `QUALITY_RUBRIC.md`. `bookengine` is not installed here, so `bookengine test` and `fetch_eu_law` were not run; law was not re-verified this round.

**Verdict.** No substantive objection remains. S1 to S4 and C1 to C6 are resolved, apart from three wording residuals (R1 to R3) that are cosmetic and need only an edit pass. T0 and T3 are consistent everywhere (both *open*).

**Prose word count** (outside tables, code, captions, alt text, citations, ledger-ID lists and Sources; the Answer in brief and Summary included): about 6,870. Under the 7,000 ceiling by about 130, so the three fixes below must not add net words.

## Status of S1 to S4

- **S1 resolved.** "Rationing" is defined once in "What the chapter does not claim" (allocation rules that decide who gets capacity first, distinct from capacity prevented). Proposition 2, the Answer in brief, the counter-position answer, the T0 verdict and the Summary now say "allocation rules" or "national allocation rules". The German first cycle is stated as 23.4 GW of 156 GW with no split by type, so what was not offered is unknown. The word is used consistently in the question, proposition 2, the Answer in brief, the T0 verdict and the Summary, with the exceptions in R1.
- **S2 resolved.** The Answer in brief and Summary no longer say "fails for growth". They say contradicted for Ireland, for Swedish connection requests (36% of the peak "as requests and not as load") and, in the United States, by a model; "European growth is not measured against total load growth". The answer paragraph states the same.
- **S3 resolved for the cases raised.** Data4 *expected*; xAI "not a supply date, so no label"; EnEfG row in Table 18.3 labelled with its condition; Berkeley Lab labelled at both places. One residual (R2).
- **S4 resolved.** The uncited clause on industry requests is gone; the 2030 date is *expected*, on the instrument.

## Status of C1 to C6

C1 resolved (figure paragraph reads top to bottom, no permit). C2 resolved (proposition 7 carries "on the assumed range, until Chapter 15"). C3 resolved in substance (the Summary is three paragraphs and shorter; process wording is gone; the GHG block is still long but is the evidence for proposition 4). C4 resolved (one boundary term, "lifecycle intensity, E5", used in text, worked example, YAML and the Nordvik paragraph). C5 resolved (B58 is under proposition 1; "sections 1 and 2, as issued"). C6 resolved (comma fixed; "scope possibly differing" added; see R3).

## Checks requested

- **Consistency of "rationing".** The word appears in the defined sense in proposition 2 and the Answer in brief ("rules that ration capacity"). It is used loosely in two places in the later text (R1).
- **Label rule applied uniformly.** Yes for every date in Tables 18.2 and 18.3 and for every forecast figure, with one clause outside the three labels (R2).
- **Summary has no new claim.** Confirmed: each sentence restates the Answer in brief, a proposition or a verdict. The Chapter 19 pointer is a transition.
- **T0 and T3 verdicts.** Opening, question box, Answer in brief, verdict section and Summary agree: T0 (present step) open, with a falsifier; T3 (durations) open, with the fast-gas counter and no European duration found.
- **Arithmetic.** Unchanged and correct (round 3 recomputation holds; 77.1 GWh, 0.37%, 2,700 and 25,800 t, 5.55 x 10^13 tokens, 2.1 and 5).

## Cosmetic residuals (do not block closing)

**R1. "Rationing" drifts outside its definition (rubric 23).** T0 verdict: "a new AI facility in a rationed area"; "What follows": "If rationing binds as T0 expects". Under the definition an area is not "rationed" and allocation rules do not "bind"; T0 is a claim about L5 and L4 limiting capacity, not about rules. Remedy: "in an area where demand concentrates under national allocation rules" and "If power limits capacity, as T0 expects,".

**R2. One future clause carries an attribution, not a label (rubric 16).** NERC: "the risk could quickly increase as load grows (its projection)". Remedy: "(*expected*, on NERC's statement)", or cut. The Duke headroom, ENTSO-E's "may remove several GW" and EirGrid's "if nothing is done" are modelled or conditional estimates with named sources and I do not require labels for them.

**R3. Rounding in the Germany figure.** "About 15% of 2,980 MW ... almost 500 MW": 15% is 447 MW. Remedy: "about 450 MW (the source says almost 500)".

## What to keep

The definition box; the T0 falsifier and the fast-gas counter; Table 18.1; the label rule with dates; the bias-direction sentence; the sensitivity result in the Tokens paragraph; the zero market-based figure beside the lifecycle figures.

## For the editor and integrators

Apply R1 to R3 as word-neutral edits. Chapter 25 must still fix Nordvik's electricity area. Chapter 15's measured joules per token should replace the assumed 5 J. Run `bookengine test -q`, `audit_references` and `fetch_eu_law check` where the engine is installed. I did not commit or push.
