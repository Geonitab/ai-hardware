# Editor report, Chapter 4 (GPUs)

Date: 2026-12-04. File edited: `docs/04_gpus.md` only. No number, grade, citation number or claim was changed. Prose length by the critic's method (comments, code, `## Sources`, table rows and citations stripped, headings kept): 6,931 before, 6,971 after, ceiling 6,990. `bookengine` is not installed here, so `bookengine test`, `format_citations --check` and `audit_references` were not run.

## Changes from critic_04_r4

- m1: section 6, InferenceX on Rubin: "(section 3)" is now "(sections 2 and 3)".
- m2: section 3, InferenceX limits: E1 for throughput now reads "except the Rubin run (section 6)". The ledger row 04c-26 was not touched (out of scope); the integrators should record E4 there.
- m4: section 2, balance of the part: one added sentence says that AMD's page sets 20 and 5 beside Rubin's 18 and 4, which is why both are read as dense, and that were the MI455X's 20.1 sparse the ratio would be 2.0 and the FP8 ridge 431, not 863.
- m5: that sentence now cites 419 and 411 for the NVIDIA pages and 433 for the AMD page.
- m6: figure caption now says B200 and B300 availability rests on an undated page (Table 4), matching the Table 6 caption.
- m8: the NVIDIA ten-times projection is labelled *speculation* (NVIDIA's projection) instead of *expected*; the redundant "a projection and not a result" was shortened.

## Other changes

- Serial comma added in about 30 prose lists (the chapter used none). Lists of numbers inside tables, and number series such as "295, 206, 312 and ...", were left as they are.
- Table 7: removed the extra blank line after the caption.
- Source 40: stray space before the full stop corrected (`(68th edition).*`).
- Cuts to pay for additions: "Each proposition is supported in the section named." and "and not about measured speed" in the Table 6 paragraph.
- Checked and found clean: British spelling (the only American forms are in product or source titles, such as "Data Center GPU Max" and "optimizations" in a bibliography title), no em-dashes or en-dashes, no "decides" for a system, no anthropomorphism, sentence-case headings, citation form with `29_references.md`.

## Flags for the author (not changed)

1. m5 asks for 419, 411 and 433 to support "three of its pages", but the sentence names two NVIDIA pages (419, 411) and one AMD page (433). Either a third NVIDIA page (the blog, 420?) is meant and is uncited, or "three" should read "two". I did not verify what 411 shows for Rubin.
2. Proposition 5 says AMD reported its lead customers' first Helios racks online "in the third quarter of 2026". Table 4 and section 6 quote "brought their first Helios racks online quickly" with volume shipment in the quarter; the source may not date the racks to Q3. Check against source 435.
3. "1.000 EFLOP/s" (section 7, JUPITER) is correct as exaflops but reads as one thousand to a Swedish or English reader beside Table 8's "1,000.0 PFLOP/s". Consider "1.0 EFLOP/s".
4. m7 stands: MLCommons counts graded "E3 by analogy" do not fit the E3 definition in the opening; cut to "ungraded" if Chapter 2 does not cover it.
5. m3 and m10 (ledger, trace and open-issues bookkeeping; stub chapters) are outside this file and were not touched. Source 452 must stay in the renumbering list.
6. Table 4 B200 row: the "Label" cell mixes a grade and a status ("Specification E3; availability rests on ..."); left as is.
7. The serial comma was not added in table cells or in the Sources list.
