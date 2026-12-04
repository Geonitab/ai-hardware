# Critic report, Chapter 6, round 6 (2026-12-04)

Chapter: `docs/06_dataflow_wafer_scale_and_fpgas.md` at commit db31b95 ("Editorial pass, Chapter 6"; not edited). Checked against `research/QUALITY_RUBRIC.md` (1 to 30), `research/WRITING_PLAN.md`, `docs/CHAPTER_AUTHORING_GUIDE.md`, `critic_06_round5.md`, `revision_06_round5.md`, `editor_06.md` and `factcheck_06_round5.md`. Each round-5 objection was checked against the text, not the log. This is the last permitted round.

Totals: 1 SUBSTANTIVE, 6 COSMETIC (7 objections).

## Part A. Round-5 objections checked against the text

| Round 5 | Status |
|---|---|
| 1 (concurrency reading not weighed against the new arithmetic) | Resolved. "Neither reading can be excluded" is gone; the Open question now applies the batch arithmetic, concludes that concurrency alone explains little, keeps the pipeline-latency reading, low utilisation and a non-per-user 450, and keeps T0 open. Arithmetic recomputed below: correct. The 4-wafer premise is flagged as unestablished earlier in the same paragraph (see objection 3). |
| 2 (Proposition 1 "say") | Resolved: "Three kinds of evidence are consistent with SRAM changing the outcome; none isolates the cause". |
| 3 (italic *observable* in the Summary) | Resolved: "What would settle it is a published, audited result ... of which none was found". The label is no longer used in a second sense; no stray *observable* remains in the text. |
| 4 to 9 (cosmetic) | All applied as logged: "at one stream and short context"; GPU capacity clause (eight H100 at most about 15 such users); "all providers whose hardware the page does not state"; "304 to 607"; "in Edinburgh, in the United Kingdom"; "Llama 3.1 70B shape with a 16-bit cache". |
| 10, 11, 12 | Left, as accepted (10 acceptable, 11 to editor, 12 in open issues). |
| Fact-check B11 | Corrected: "3.3 times SambaNova's plain mean of four workloads, 418" (1,399.4 / 418.0 = 3.348). Ledger 6Z-20 agrees. |
| Editor pass | Applied: USD for dollars, "queuing", "procures". Nothing changed in a number. |

## Arithmetic recomputed independently

- KV cache: 2 x 80 x 8 x 128 x 2 B = 327,680 B per token; x 100,000 = 32.77 GB; 0.745 of a 44 GB wafer; 4 x 44 - 140 = 36 GB spare, one such user (1.1). gpt-oss-120b: 18 dense layers x 2 x 8 x 64 x 2 B x 100,000 = 3.69 GB ("about 3.7 GB"). Correct.
- Intensity at 100,000 tokens: weight operations 1.4 x 10^11 B; attention 2 x 2 x 64 x 128 x 10^5 x 80 = 2.62 x 10^11 B; bytes 140 GB + 32.77 GB x B. B=1: 4.02e11 / 1.728e11 = 2.33; B=5: 2.01e12 / 3.04e11 = 6.62; limit 4.02e11 / 3.277e10 = 12.3. Weights only 0.81, 2.30, 4.27. Correct.
- H100 ridge 1,979 / 3.35 = 591 (FP16, sparse), 1,181 at INT8, half if dense: "300 to 600" correct. WSE-3 125 / 21 = 5.95: "about 6", B of a few. Eight H100 users: (640 - 140) / 32.8 = 15.2, "about 15". Correct.
- Streams (new): 4 x 62.5 PFLOPS = 250 PFLOPS dense; / 1.4e11 = 1.79e6 tokens/s (3.57e6 sparse); / 450 = 3,968, "about 4,000". Caches at 1,000 tokens: 0.328 GB x 3,968 = 1.30 TB, "about 1.3 TB". Spare 36 GB / 0.328 = 109.9 (110), at 4,000 tokens 36 / 1.311 = 27.5 (27), at 100,000 tokens 1.1 (one). 110 x 450 = 49,500 tokens/s x 1.4e11 = 6.9e15 FLOPS = 2.8 per cent of 250 PFLOPS: "under 3 per cent". All correct and ledger 6Z-22 agrees. The argument is sound as conditioned: it uses compute only (the bandwidth slope would make the limit tighter, as the ledger notes) and the 4-wafer SRAM premise.
- Ratios: 150,000 / 450 = 333 and 600,000 / 450 = 1,333 ("330 to 1,300"); 450 / 191.4 = 2.35 and 450 / 95.7 = 4.70 ("2.4 to 4.7"); 450 / 274.3 = 1.64, 450 / 457.1 = 0.98; Cerebras 1,399 / 374 = 3.74, / 37 = 37.8, / 290 = 4.8; 1,399.4 / 418 = 3.35; Groq 374 / 290 = 1.29, / 229 = 1.63, / 37 = 10.1; 618 / 241 = 2.56; USD 0.76 / 0.0727 = 10.5. Time per task 73,460 / speed reproduces the column to rounding. Table 6.1, 6.2 counts (304, 607, 78, 156, 2, 3, 3, 5, 140, 280, 2, 4 wafers) and every YAML ceiling and margin (47.9, 114.3, 600,000, 548,571, 35.1; 2.4, 5.7, 30,000, 27,429, 1.8) reproduced. Hansa 2 x 27 = 54 and 4 x 27 = 108 kW. No arithmetic error found.
- Citations: 74 distinct IDs cited, 74 listed, no difference (script). No em-dash or en-dash in the file.

## Substantive objection

**1. Rubric 23, 26 (and 21: what the Summary says T0 established). SUBSTANTIVE.**
Location: Summary, "T0 is open: reported per-stream speeds are far below the off-chip ceiling, which shows that it does not set them, not which layer binds"; Open question, last sentence "The off-chip ceiling does not set the per-stream speeds, which does not show which layer binds"; Answer in brief, "every reported speed of an SRAM-resident design sits far below it".
Problem: "the off-chip ceiling" is used in two senses. Defined by the chapter (Answer in brief, Summary first paragraph) as the ceiling that off-chip bandwidth imposes on single-stream decode, which SRAM lifts, its values are Table 6.1's GPU rows, 48 to 457. The chapter's own reading then states that 450 is 2.4 to 4.7 times above the four- and eight-H100 ceilings and about level with eight MI355X, so the reported speed is not "far below the off-chip ceiling"; it is far below the wafer's on-chip SRAM ceiling (150,000 to 600,000), which is a different ceiling. Read literally, the T0 sentence in the Summary (the chapter's stated finding for T0) is false against Table 6.1, and "shows that it does not set them" is trivial for a design whose weights are not read off chip. The Answer in brief sentence is saved only by reading "it" as the lifted ceiling, which is not its grammatical antecedent. A hostile reader takes the Summary's T0 finding as the contradiction it literally is.
Resolution (one phrase each): Summary: "reported per-stream speeds are 330 to 1,300 times below the wafer's SRAM ceilings (Table 6.1), which shows that bandwidth to SRAM does not set them, not which layer binds". Open question last sentence: "The SRAM bandwidth ceiling does not set the per-stream speeds, which does not show which layer binds". Answer in brief: "far below the lifted ceiling".

## Cosmetic objections

**2. Rubric 21. COSMETIC.** Summary: "What would settle it is a published, audited result": the antecedent of "it" follows a run of three *expected* statements; say "What would settle T0 and the hierarchy". 

**3. Rubric 3, 26. COSMETIC.** Open question: the second-reading arithmetic (36 GB spare, 4 wafers) rests on the premise the paragraph calls unestablished (weights held in SRAM across four wafers). Say "on that premise" before "concurrency alone explains little".

**4. Rubric 1. COSMETIC (carried).** The Answer in brief is about 300 words and omits the MLPerf absence and Europe that the Summary carries; it contradicts none. Left to the editor in round 5; not blocking.

**5. Rubric 29. COSMETIC (editor, left for the author).** Table 6.3 decimals (104; four decimals on CoreWeave and DeepInfra costs); the hard sentence in Proposition 1 on the 450 lower bound; the Corsair Limitation cell of about 110 words; ASCII "x" and "10^9" in arithmetic. None changes a claim.

**6. Rubric 17. COSMETIC (carried).** "The T1 verdict is by argument" appears in Proposition 1 and the Summary; acceptable.

**7. Rubric 4, 10, 13, 23. COSMETIC (carried, open issues).** Groq 2020 and 2022 papers read at abstract level; Chapter 2 is a stub, so its two senses of "binding constraint" (speed, capacity) are unchecked against it; source 716 lives in `bibliography_07.md`; `29_references.md#source-6xx` links resolve only after integration; repetition of the Groq licence and the SambaNova 114 and 132 figures.

## Rubric items checked and found satisfied

1 (question box; Answer in brief and Summary agree apart from objection 1), 2 (six propositions, each supported), 3 (counter-position at its best, with its evidence, and conceded where the arithmetic requires it), 4 to 7, 8, 9, 10, 11, 13 (all sources listed; no placeholder), 14 (only *AI Governance*, source 2), 15, 16 (every future statement labelled *expected* with a basis: Cerebras 700 MW and 750 MW, SN50, Groq 2027, AMD last delivery, Microsoft retirement, the hierarchy with its falsifier; the one label misuse is removed), 17, 18 (no legal statement needing an article), 19, 20 and 21 (T1 and T0 tested, T2 and T5 touched, stated in the opening and Summary; Summary says supported by argument or open, and why), 22 (not this chapter), 24, 25 (grades E1 to E5 in text and tables; peaks called specifications; announced products not described as available; boundaries stated), 27 (structure, YAML parses, canonical profiles), 28 (about 6,300 words against the plan's 4,500 to 7,000), 29 (British English, no em-dashes), 30 (diagram unchanged, within limits).

Rubric 12 (fact-check, zero mismatches) is met only to round 5's text: the round-5 fact-check found one mismatch (B11), which is corrected, but the sentences added or changed afterwards (the 6Z-22 paragraph, B11 wording, "expands Cerebras' European capacity", "in collaboration with Equinix", the editor's three edits) have not been re-checked against the live sources. I recomputed the arithmetic and the 3.3 figure and did not re-open the sources; the two new quotations are unverified by me.

## Counts and verdict

1 SUBSTANTIVE (1: rubric 23, 26, 21), 6 COSMETIC (2 to 7). Round-5 substantive objections: 3 of 3 resolved. Fact-check mismatches: 0 known, but the edited sentences are unchecked.

VERDICT: CANNOT CLOSE. The three round-5 substantive items are genuinely resolved and the new streams, KV cache, spare capacity and utilisation arithmetic is correct and supports its conclusion. One substantive item is left: "the off-chip ceiling" is used for two different ceilings, so the Summary's T0 sentence is literally contradicted by Table 6.1. It is a three-phrase fix that touches no argument. The chapter can close once it is made and a targeted fact-check of the round-5 and editor-edited sentences (stop rule b) finds no mismatch. Round 6 is the last permitted round: if the author declines a further pass, record objection 1 in `research/open_issues_06.md` rather than closing with it unrecorded.
