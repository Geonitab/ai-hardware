# Editor report, Chapter 5 (TPUs and custom ASICs)

Date: 2026-12-04. File edited: `docs/05_tpus_and_custom_asics.md` only. No number, grade, label, citation or claim was changed. Prose length by the critic's method (comments, code, `## Sources`, table rows and citations stripped, headings kept): 6,887 before, 6,898 after, ceiling 6,900. `bookengine` is not installed here, so `bookengine test`, `format_citations --check` and `audit_references` were not run; no citation text was touched.

## Changes

- Serial comma added in about 40 prose lists (the chapter used none), following Chapter 4 (`research/editor_04.md`). Examples: "L1 Silicon, L2 Memory, and L3 Interconnect"; "W1 Train, W2 Prefill, and W3 Decode"; "Google, Amazon, Microsoft, and Meta"; "Maia, or MTIA"; "host CPU, memory, and networking". Not changed: number series ("v5.0, v5.1, v6.0 and v6.1", "Propositions 1, 6 and 8"), table cells, the Sources list, and pairs.
- "The baseline decides what a table shows" and "capacity, which decides whether weights and KV cache fit" now read "determines" (no delegation exists for "decides").
- Table 5.10 caption added to the usage-mode table in "Across the usage modes", which was the only table without a numbered caption (10 words, the whole of the length increase).
- Checked and found clean: British spelling (the only American forms are in product or source titles), no em-dashes or en-dashes in prose, no anthropomorphism of chips or models, sentence-case headings, citation form `29_references.md#source-N`, defined terms (L1 to L3, W1 to W3, T0 to T5, E1 to E5, token ledger, usage mode names Mode 0 to Mode 5 as in the series), *observable*, *expected* and *speculation* in italics, Sources list numbered 1 to 94 with a citation each.

## Flag for the author: Huawei Ascend 950DT label (Table 5.5)

The row labels 950DT *expected* (Q4 2026). The chapter's own rule requires that an *expected* statement be dated or contracted and rest on a delivered predecessor of the same class and scale or a reported milestone. The basis here is a chain of two readings: (1) the 2025 keynote (source 550) builds the Atlas 950 SuperPoD from 950DT chips; (2) the 17 September 2026 keynote (source 551) says that SuperPoD is in "large-scale commercial use". If the chain holds, the chip has shipped and the label is sound. But the chapter itself says there is "no chip, count or independent confirmation", and the link between the two keynotes is the book's inference, not a statement by Huawei about the 950DT. By the same rule, 950PR is *speculation* because its date passed without confirmation. Options: (a) keep *expected* and say in the cell that the link is the book's reading of two keynotes; (b) relabel *speculation*, consistent with the "no milestone" arm of the rule, as the 950DT date (Q4 2026) has 27 days left and no chip-level evidence; (c) cut the dependency on the second keynote. I recommend (a) at least, since the cell currently presents the inference as the basis without saying whose it is. Not changed. This matches R4-2 in `research/open_issues_05.md`.

## Other flags for the author (not changed)

1. Table 5.5 and the summary count Huawei 960 and 970 as *speculation* with "no production evidence"; consistent, but the 960DT "pulled forward to Q1 2027" is a dated statement with no stated basis, so the *speculation* label is the only one that fits. No action needed unless the 950DT label changes.
2. Answer in brief: "its second source, a merchant GPU, is also US-designed" has an unclear antecedent ("its" could be AWS's Inf2 or Trainium). Suggest "the second source for these parts, a merchant GPU, is also US-designed" (no change in length).
3. Tables 5.3 and 5.4 mix grades in single cells ("E3, E4"; "E2 for the specification, E4 for performance claims"). Left as is.
4. "Sao Paulo" lacks the tilde (AWS prints it that way in region names; kept).
5. Proposition 7's falsifier uses "more than 10 points" and "more than twice the widest spread of 4 points"; the arithmetic agrees (10 is more than 8), but the two thresholds read as one. Consider stating only one.
6. The chapter is at the ceiling (6,898 of 6,900), so any author addition needs an equal cut.
7. The serial comma was not added in table cells or the Sources list, as in Chapter 4.
