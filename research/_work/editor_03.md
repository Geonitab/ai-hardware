# Editor notes, Chapter 3 (docs/03_from_cpu_to_accelerator.md)

## Changes by category
- Redundancy removed (about 80 words): Horowitz sentence in "The end of the free lunch" (kept in "What this means"); "Memory and training time are named together..." after AlexNet (kept in "What this means" and Summary); filler line opening "What this means"; "because neither series measures demand or unit cost" (repeated in the same paragraph); "neither shows demand, and neither shows unit cost" merged; duplicate "cannot answer" in the counter-position; parentheticals after "AlexNet" and "the first TPU" in "On T0" (both are in the timeline table); "built for this chapter" in Summary.
- Sentence length: ASML sentence split into three; Hennessy and Patterson sentences recast in the active voice or tightened ("size the change", "thermal design power is the limit"); the Dennard line-delay clause recast; EUV-node sentence reordered.
- Checked and unchanged: British spelling, serial comma, sentence-case headings, no em-dashes, no rhetorical questions, dates ISO or long-form, jargon glossed once (MOSFET, subthreshold leakage, SPECint, Amdahl's law), required sections present (Across the usage modes, Nordvik Region and Hansa Mutual, What this means, Summary, Sources), citation form `29_references.md`.

## Left for the author, and why
- Prose is long-winded in places but the sentences carry claims or grades (proposition list, answer in brief, "On Europe and T5"); cutting could alter meaning, so only about 80 words were removed, below the 100 to 200 aimed at.
- The "answer in brief", proposition 4, "On T0" and Summary paragraph 2 repeat the same memory finding; the first two are canon-like and carry a "Wrong if" clause, so they stay.
- "Revenue is not a limit" (NVIDIA section) is terse; wording could alter the claim.
- `format_citations --check` reports 395 problems (sources 395 and 399 among them not in the bibliography). The check covers the whole book and was not caused by this edit; the bibliography file needs the author's attention.

## Word count (prose excluding tables, code, headings, captions, Sources; list items included)
- Before: 6,729 (citations excluded) / 7,074 (citation links counted as words).
- After: 6,649 (citations excluded) / 6,994 (citation links counted).
- Cap 6,800 is met when citation links are not counted; it is not met if they are.

## Validators
- validate_heading_capitalization: pass. validate_figure_captions: pass.
