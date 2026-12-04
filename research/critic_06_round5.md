# Critic report, Chapter 6, round 5 (2026-12-04)

Chapter: `docs/06_dataflow_wafer_scale_and_fpgas.md` at commit fbe728a ("Revise Chapter 6 (round 4 revision)"; not edited). Checked against `research/QUALITY_RUBRIC.md` (1 to 30), `research/WRITING_PLAN.md` (0.1, 1, 1.1, brief 2.1 Chapter 6), `docs/CHAPTER_AUTHORING_GUIDE.md`, `research/critic_06_round4.md`, `factcheck_06_round4.md`, `revision_06_round4.md` and the ledger rows 6Z-15 to 6Z-21. Each round-4 objection was checked against the text, not the log.

Totals: 3 SUBSTANTIVE, 9 COSMETIC (12 objections).

## Part A. Round-4 objections checked against the text

| Round 4 | Status | Residue |
|---|---|---|
| 1 (66 LP30 chips) | Resolved. Removed; the text says the LPX attention layers and their cache sit with the GPUs and are not sized here; reason 1 reworded as footprint, cost unsettled. | None. |
| 2 (batch and KV) | Resolved in substance; arithmetic recomputed below and correct. Weight reads amortise, cache reads do not; both counts given; T1 verdict "fit depends on batch and on context length"; YAML rule line added. | Consequence for the open question not drawn (objection 1). |
| 3 (450 per user) | Resolved in the first reading, Answer in brief, Summary, Table 6.4. | None. |
| 4 (Groq in the Answer) | Resolved ("documented as SRAM-resident in design ... the sources do not say it serves this model from SRAM"). | None. |
| 5 (Gemma bound reason) | Resolved; YAML comment aligned. | None. |
| 6 (Hansa verdict) | Resolved: no verdict; the missing budget is stated; the test is rack density and liquid cooling (Chapter 16). | None. |
| 7 (27,800 systems) | Resolved; the count is dropped and the boundary question stated. | None. |
| 8 to 16, 18, 19 | Resolved ("four groups"; "70B-class dense"; "of an SRAM-resident design"; Answer in brief aligned; 3.4 to 3.7; heading "Batch and cost per token"; "capacity", "not shown to serve European customers"; Summary wording; hierarchy weighed against the contracted wafer-scale demand; closing action sentence). | See objections 5 and 6. |
| 17 (length) | Withdrawn as an objection. Rubric 28 points to WRITING_PLAN section 1 (4,500 to 7,000 for Chapter 6); prose is about 6,300 words by my count. The guide's 5,500 yields to the plan's chapter range. | None. |
| 20 (carried) | Still open as recorded in `open_issues_06.md` (Groq papers abstract-level, Chapter 2 stub, 716 in bibliography_07, link resolution, repetition of the 114 and 132 figures). Not blocking. | |
| Fact-check mismatches B19, B21, B22, A09, A10 | Corrected in the text as read: "announced on 12 November 2026 that it had signed contracts for additional capacity"; Blackhole and Corsair stated with their SRAM and excluded from the basis for a stated reason; "states no concurrency level" with the quotation "enables many concurrent users"; comma in item 74; "capacity" and "live capacity". Ledger 6Z-14, 6Z-17, 6Z-18 agree. A new fact-check of the edited sentences is still required (stop rule b). | |

## Arithmetic recomputed independently

Inputs: Llama 3 paper, 70B column (80 layers, model dimension 8,192, 64 heads, 8 key-value heads; head dimension 128), as checked in rounds 3 and 4; H100 SXM page (3,958 TOPS INT8 and 1,979 TFLOPS FP16 with sparsity, 3.35 TB/s) ([677]); WSE-3 (125 PFLOPS sparse, 21 PB/s) ([601]).

- KV cache: 2 x 80 x 8 x 128 x 2 B = 327,680 B per token; x 100,000 = 32.77 GB; 0.745 of a 44 GB wafer; 4 x 44 - 140 = 36 GB, one such user. Correct.
- Per step, batch B, 16-bit weights, 100,000 tokens: weight operations 2 x 70 x 10^9 x B = 1.4 x 10^11 B; attention operations 2 x 2 x 64 x 128 x 10^5 x 80 = 2.62 x 10^11 B (8 operations per cache byte: 8 query heads share each key-value head, 2 operations per multiply-add, 2 bytes). Bytes: 140 GB + 32.77 GB x B.
- Weights only: 0.81 (B=1), 2.30 (B=5), 4.27 (B to infinity). Reproduced.
- With attention: 2.33 (B=1), 6.62 (B=5), 11.3 (B=50), 12.2 (B=1,000), limit 12.27. Reproduced ("2.3, 6.6 and about 12").
- H100 ridge: 1,979 / 3.35 = 590.7 (FP16, sparse); 295.4 if dense is half; INT8 3,958 / 3.35 = 1,181, so B of about 590 at 1 byte per weight (2B operations per byte) and 295 dense: "300 to 600" correct. WSE-3 125 / 21 = 5.95, B of a few: correct.
- The conclusion follows: intensity of at most about 12 against a ridge of 295 to 590 means bandwidth-bound at every batch on a GPU (it is more so in practice, since decode attention is not run at tensor-core peak). On a wafer the ridge (6) is crossed at B of about 5, but one user fills three-quarters of a wafer, so capacity binds first; the chapter says this. "The family wins less as batch grows" is correctly confined to short context. The two counts are both stated and the omitted attention term is disclosed. No arithmetic error found in the new text.
- Also reproduced: Table 6.1, 6.2, 6.3 ratios and the YAML ceilings and margins (parsed and recomputed: 47.9, 114.3, 600,000, 548,571, 35.1; margins 2.4, 5.7, 30,000, 27,429, 1.8).

## Substantive objections

**1. Rubric 3, 26. SUBSTANTIVE.**
Location: Open question, "The second is an operating choice ... Neither reading can be excluded"; Answer in brief and Summary rely on "does not show that another layer binds".
Problem: The chapter's own new arithmetic bears on the second reading and is not applied. The operating-choice reading says a provider serving many concurrent streams per wafer shows per-stream speeds far below the batch-1 ceiling. But weight reads amortise over the batch (Batch subsection), so per-stream speed stays at the bandwidth ceiling until the wafer reaches its compute ridge, at a batch of about 5 to 6 (6 operations per byte). Beyond that the aggregate is compute-limited: four WSE-3 at 125 PFLOPS sparse make 4 x 125 x 10^15 / 1.4 x 10^11 = 3.6 million tokens per second in aggregate (1.8 million if dense is half; my arithmetic, E5). For a per-stream 450 that means about 4,000 concurrent streams (at dense peak), whose caches at even 1,000 tokens each (0.33 MB per token) need about 1.3 TB, against the 36 GB the four wafers have spare. The spare space holds about 110 users at 1,000 tokens, 27 at 4,000 tokens and one at 100,000; at those counts the compute limit still allows per-stream speeds of 16,000 to 1.6 million tokens per second. So on the chapter's inputs concurrency, taken alone, cannot account for 450 per stream unless utilisation is below about 1 per cent of the sparse peak. "Neither reading can be excluded" is therefore stronger than the chapter's own numbers allow; what remains open is whether the cause is the pipeline latency of the first reading, a low utilisation, or a per-stream speed that is not the 450 (the per-user question).
Resolution: add two sentences after "Neither reading can be excluded", or reword it: "On the figures of the batch subsection the second reading needs about 4,000 streams for 450 each, whose caches exceed the 36 GB spare by far; concurrency alone then explains little unless utilisation is far below peak. The first reading, a lower utilisation, or a 450 that is not per user, remain." Keep the T0 finding open.

**2. Rubric 3, 4. SUBSTANTIVE.**
Location: Proposition 1, "Three kinds of evidence say that SRAM changes the outcome".
Problem: The sentence says the evidence says it. The chapter's own text then grades two of the three as vendor reports (E4), one as an E2 paper on the previous wafer generation against an older GPU and the authors' baselines, and states for the third (the snapshot) that "it does not show cause" and is "consistent with" the architecture raising speed for one provider. The Summary uses "consistent with"; the proposition does not. A hostile reader takes the first sentence as the finding.
Resolution: "Three kinds of evidence are consistent with SRAM changing the outcome; none isolates the cause".

**3. Rubric 16, 23. SUBSTANTIVE (lowest).**
Location: Summary, "The *observable* test is a published, audited result from a vendor of the family".
Problem: *Observable* in italics is the book's label for a future statement ("happening now and documented", AI Governance, Chapter 22). Here it is an adjective for something that could be observed in future, so the label is used in a second sense, and a future statement (an audited result that does not yet exist) carries the label that says it exists. Nowhere else in the chapter is the label applied.
Resolution: "The test is a published, audited result from a vendor of the family (not yet available)".

## Cosmetic objections

**4. Rubric 3, 26. COSMETIC.** Nordvik paragraph: "The screening rejects nothing on speed" omits that the ceilings are single-stream and short-context (the YAML rule and the paragraph after the YAML say so). Add "at one stream and short context".

**5. Rubric 3. COSMETIC.** Batch subsection: "on a GPU long-context decode stays bandwidth-bound at every batch" is true but a GPU's batch at 100,000 tokens is itself capped by memory (eight H100: 640 GB, 140 GB weights, 32.8 GB per user, so at most about 15 users). One clause would show that the claim holds in the range that exists, and that capacity binds the GPU too.

**6. Rubric 23. COSMETIC.** Proposition 3, second reading: "10 times DeepInfra's 37, whose hardware the page does not state" has an ambiguous antecedent; say "all of which are providers whose hardware the page does not state".

**7. Rubric 1, 28. COSMETIC.** Summary "300 to 600 first-generation Groq chips" against Table 6.2 (304 and 607) and the Answer in brief "600"; write "about 300 to 600" or "304 to 607".

**8. Rubric 11. COSMETIC.** Proposition 6: "the cluster is in the United Kingdom". The cited release names the University of Edinburgh's EPCC; the location is general knowledge, not stated as such. Add "(Edinburgh)" or drop.

**9. Rubric 26. COSMETIC.** YAML: `bytes_per_weight: 1` and the third decision-rule line quotes a 16-bit cache (33 GB) for a 70B model of Llama 3.1 shape. Say "Llama 3.1 70B shape, 16-bit cache" so that an 8-bit screening is not read as including it.

**10. Rubric 17. COSMETIC.** The T1 verdict sentence sits in Proposition 1 ("The T1 verdict is by argument") and not only in the Summary; acceptable as the proposition's own statement, but the Summary already carries it.

**11. Rubric 1. COSMETIC.** The Answer in brief (about 300 words) omits the MLPerf absence, the commercial record and Europe that the Summary carries; it contradicts none. Shorten or leave to the editor.

**12. Rubric 4, 10, 13, 23. COSMETIC (carried; recorded in open issues 40 to 51).** Groq papers read at abstract level only; Chapter 2 is a stub, so the two senses of "binding constraint" (speed, capacity) and the ledger terms need a check against it when written; source 716 lives in `bibliography_07.md`; `29_references.md#source-6xx` links resolve only after integration; repetition of the Groq licence and the SambaNova 114 and 132 figures.

## Rubric items checked and found satisfied

1 (question box; Answer in brief consistent with the Summary), 2 (six propositions), 3 apart from objections 1 and 2 (counter-position stated at its best, with its evidence, and its first reason conceded where the arithmetic requires it), 5 to 7, 8 and 13 (74 distinct IDs cited and listed; labels as bibliography), 9, 10, 11, 14 (only *AI Governance*, source 2, for series conclusions), 15, 17 (apart from 10), 18 (no legal statement needing an article), 19, 20 and 21 (T1 and T0 tested, T2 and T5 touched, stated in the opening and Summary; Summary says supported by argument or open, and why), 22 (not this chapter), 24 (no anthropomorphism), 25 (grades E1 to E5 in text and tables; peak figures called specifications; announced products not described as available; boundaries stated), 27 (structure; YAML parses; identifiers per profile), 28 (within the plan), 29 (no em-dashes or en-dashes; British English), 30 (diagram unchanged). Future statements are labelled *expected* with a basis (Cerebras 700 MW, SN50 shipping, Groq 2027, AMD last delivery, Microsoft retirement, the hierarchy, with its falsifier).

## Counts and verdict

3 SUBSTANTIVE (1 to 3), 9 COSMETIC (4 to 12). By rubric: 3 and 26 (1), 3 and 4 (2), 16 and 23 (3).

VERDICT: CANNOT CLOSE. The seven substantive objections of round 4 are genuinely resolved and the new batch and KV arithmetic is correct and supports its conclusion. Three substantive items remain: the one that matters is objection 1, where the chapter's own new arithmetic undercuts the "operating choice" reading that it keeps open, and the other two are single-sentence wording (the proposition's "say", the italicised label in the Summary). All three are a few sentences and none reopens the argument. Round 6 is the last permitted round. It can close if these three are fixed, the fact-check of the round-4 and round-5 edited sentences finds no mismatch (stop rule b is not met until it runs on the edited text), and the editor's pass is applied; the cosmetic items go to the editor. Anything left after round 6 goes to `research/open_issues_06.md`.
