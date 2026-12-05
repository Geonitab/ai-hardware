# Critic report, Chapter 14, round 3 (final)

Date: 2026-12-04. Chapter: `docs/14_inference_hardware.md` (read in full). Checked against `research/QUALITY_RUBRIC.md`, `research/critic_14_r2.md` with its Round 2 responses, `research/editor_14.md`, `research/claims_14.md` (spot rows), and `docs/15_generations_of_tokens.md` (Table 15.3 and the 0.57 to 0.70 ratio). The chapter and `docs/29_references.md` were not edited. `bookengine` was not run (not installed in the sandbox, per the writer).

## A. Round-2 objections

Resolved, verified in the text: R2-1 (MI355X 3.7 and 2.1 per cent, Interactive 0.57 to 0.70, NVIDIA's measured 1.5 times beside the 30 times; the 405B rack ratio is declined, and the pointer to Chapter 15 is an adequate carrier because the two cited figures already show the direction both ways), R2-2 (Proposition 7 cut), R2-3 (Epoch E5, Proposition 6 restated), R2-4 (SGLang NeurIPS 2024 venue now in the table and in Sources), R2-5 (condition in Proposition 5), R2-6 (E2 limited to the phase asymmetry), R2-7 (scope sentence, Hansa facility sentence), R2-8 (prefill half stated as one single-GPU measurement plus characterisations), R2-9, 11, 13, 14. The declines of R2-10 and R2-12 are book-wide matters for the integrators and are justified. The editor's Mooncake flag is resolved by the ledger: C14A-27 gives "about 100%" against 57% and 75% more requests, so the figures trace; the wording is still clumsy (cosmetic below). Arithmetic re-done: Tables 14.1 and 14.2 (all rows), the capacity limit of 26, the compute crossover near 200 and the YAML derived values (2.23 GB, 89.1 GB, 159.1 GB) are correct.

## B. Remaining objections

### SUBSTANTIVE

1. **Rubric 2, 17 (argument step; claim outruns its own proposition).** Proposition 7 now says that the tier changing which architecture fits is a hypothesis with no comparison found. Three later places still assert it: "The tier is therefore a design decision ... and it changes the hardware" (Latency tiers, last paragraph); Proposition 8, "What changes the hardware is the tier (Proposition 7)"; Table 14.6, Mode 4 row, "the tier fixes the hardware class". The R2-2 fix was not carried through. A reviewer reads these as the unconditional version Proposition 7 withdrew. Resolution: replace each with the supported scope ("changes the per-accelerator rate and the unit of deployment") or add "(hypothesis, Proposition 7)". Three one-clause edits. SUBSTANTIVE (small, mechanical).

### COSMETIC

2. Mooncake sentence ("about 75 per cent more requests, with about all within the decode-latency limit against 57 per cent for vLLM") is clumsy; write "about 100 per cent of requests met the time-between-tokens limit against 57 per cent for vLLM". The figures trace to C14A-27.
3. Counter-position: "the tier moves the ledger by more than the vendor does" sets a within-accelerator ratio (30 to 43 per cent) against a one-model, one-precision cross-vendor spread (2 to 4 per cent). It is marked the book's reading and "on this evidence", so tolerable; adding "on this one model" would remove the exposure.
4. Summary cites `research/open_issues_14.md`, a working file the reader cannot see; name the open items only.
5. Table 14.4 GPU row "GPUs excel in prefill" (editor flag): use a neutral verb ("report higher prefill throughput") once the paper's wording is confirmed.
6. Tier naming (Live, Completion, Deadline) still differs from `WRITING_PLAN.md` and `docs/BOOK_BLUEPRINT.md`; integrators to align, as already recorded. The *expected* sense for vendor statements (Chapter 14 against Chapter 15 line 98) also remains for the integrators.
7. Carried: a few interpretive sentences outside propositions untagged; length not re-measured against the WRITING_PLAN ceiling (writer's count about 6,970 prose words).

## Stop rule

One SUBSTANTIVE objection remains (1), a mechanical consistency fix. Everything else is cosmetic or for the integrators. After objection 1 is applied the critic list has no substantive objection; condition (a) is then met, and (b) to (e) depend on the fact-check, editor and `bookengine` runs.

## Counts

Substantive: 1. Cosmetic: 6. Round-2 substantive objections resolved: 8 of 8 (R2-1 with a justified partial decline).
