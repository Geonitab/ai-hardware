# Revision brief, round 2 (shared). Read REVISE_PREAMBLE.md first: all its rules still apply (files you may edit, bibliography discipline, checks, no commit, length ceiling 7,000 words of prose).

Inputs: the round-2 critic report `research/work/critic<NN>_r2.md`, the round-2 fact-check `research/work/factcheck<NN>_r2.md`, your round-1 reply file. Write `research/work/reply_<NN>_r2.md` (numbered like the critic's list; every objection marked done, partly done with reason, or declined with reason).

Binding decisions of the lead:
- Where a round-1 objection is marked PARTLY or NOT RESOLVED, fix it properly now; do not argue. Where the critic says a verdict does not follow from the argument, either supply the missing argument from the ledger or weaken the verdict to "open" in the Answer in brief, the body and the Summary together (all three must say the same, and the Summary adds no claim the body does not argue).
- Apply every MISMATCH, NOT-IN-LEDGER and UNVERIFIABLE correction of the fact-check, and correct the ledger rows with the same error.
- The serial (Oxford) comma is REQUIRED (docs/STYLE_GUIDE.md, AUTHOR_PERSONA.md): apply it throughout the chapter prose.
- Malformed source labels: fix the bibliography entry wording so that `format_citations --fix` derives a clean label (author or organisation, year; `n.d.` only for undated pages). Run `python3 research/integrate_refs.py` is additive only: for a changed entry also edit the line in docs/29_references.md by hand (the working-copy merge), but the fragment in research/bibliography_NN.md is the source of truth. Check the label of every citation in the chapter reads correctly, e.g. no "NVIDIA (n.d.), n.d.".
- Remove from the chapter's Sources any entry the chapter no longer cites; remove uncited entries from research/bibliography_NN.md (list what you removed in the reply file). Keep the 1..99 range only.
- Evidence grades: use only E1 to E5 as the book defines them; a preprint is E5 unless the ledger supports a higher grade with a stated reason.
- Chapter 22 is the home of the applicability and dates of NIS 2, the CRA and the reporting regimes; Chapter 23 must agree with Chapter 22's rows (e.g. CRA Article 14 reporting has applied since 11 September 2026, and Article 69(3) reaches earlier placements). Where the two chapters state the same fact, use the same words and the same ledger row.
- No new claim without a ledger row opened from the primary source this session. If you must add one, re-open the source, add the ledger row and the bibliography entry first.
Run the four checks, parse every YAML block with PyYAML, and report in under 250 words: objections done, partly, declined; claims weakened; the final prose word count; anything the lead must decide.
