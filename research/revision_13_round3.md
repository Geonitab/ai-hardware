# Revision log, Chapter 13 (Training hardware), round 3 (final fixes)

Date: 2026-12-04. Sources: `research/critic_13_round3.md` and `research/factcheck_13_round3.md`.

Length: 6,977 words by whitespace split (headings, caption and Answer in brief included; tables, code, citations and Sources excluded); ceiling 6,977 held.

## Substantive
- S1: the Answer in brief, proposition 6, the Summary and the counter-position section no longer say training is "small". They give Google (training two fifths of machine-learning energy, about 4% to 6% of all its energy), Meta (one fifth of AI power capacity, three tenths with experimentation, 10:20:70) and the Wu et al. recommendation-model split 31:29:40 (read live in arXiv 2111.00364, Fig. 3; ledger C13A-57 already held it). The verdict that the evidence is mixed for developers stays.
- S2: the Summary's Berzelius clause is deleted.

## Fact-check
1. MFU: "59.1% at 3,072 GPUs and up to 65.3% at 256 GPUs at a smaller batch" (MegaScale Table 2 read live).
2. Proposition 3, checkpoint paragraph and Summary: only MegaScale writes first to host memory; Gemini reports redundant in-memory copies and recovery from an intact replica. Dated correction notes added to ledger rows C13A-46 and C13A-47.
3. MI355X: "narrowed", with about 21% to B300 in v6.0 (86.85 against 72.01), 4.7% best to best in v6.1, and faster than B200 in v6.1; ledger note C13B-18 corrected.
4. `bibliography_13.md`: removed 1306, 1308, 1339, 1351, 1352, 1355, 1357, 1358, 1369, 1370, 1386 (grep: uncited in the chapter, other chapters and the appendix) and the duplicate 1350 (its one citation, Annex XI, now cites 1367; Sources list renumbered 1 to 79). Gaps left in the numbering.

## Minor
Annex XI "(e)" outside the quotation; "non-public" synthetic data; 989 TFLOP/s stated as not labelled by the guidelines and the book's reading as the dense BF16 peak; recital 6 as an expectation; Gigafactory *expected* placed after both deadlines; Patterson table "OpenAI-reported, footnote 14"; MLPerf Power boundary includes cooling belonging to the system under test.

## Cosmetic
- "Other run" labels became "other slice" (chapter code, and A.13.3 in `research/appendix_a_13.md`, whose printed output was realigned); the chapter script and A.13.3 still run.
- "Entry", "submission" and "row" for a benchmark result became "result" (TOP500 "entries" left, they are TOP500's).
- Opening subject made unambiguous ("The chapter tests ...").
- Build-process remark on A.13 removed from the chapter; the stale line in `research/open_issues_13.md` corrected.
- Sweden AI Factory "will start in 2026" labelled as the operator's statement, *expected* (table).
- M = 2.5 h row origin stated in the table (1.8 h scaled to about 12,000 GPUs).
- "A reading the Commission has not confirmed" (Answer, proposition 7, Summary).
- Proposition 8 and Summary: one quantified run (BLOOM, about 6 × 10^23 FLOP) and an unquantified Swedish model.
- Conclusion 6 states its premise (the model serves more than about 6 × 10^9 tokens).
- Research question shortened.

## Cuts to pay for the additions
The MareNostrum clause in the Summary, the November 2025 AI-optimised-resources clause, the GB300 and Rubin figures in the MLPerf comparison, "(the book's statements)" on the TOP500 sentence, and several short clauses.

## Not done
- C7, C12, C13, C14, C15: no change (recorded by the critic as accepted or integration steps). C7 is noted in `open_issues_13.md`.
- Annex XI wording was not re-fetched (the tool takes no annex argument).
- The two bibliography entries sharing addresses with 1203 and 1283 remain for the integrators.

## Checks
Throwaway copy `/tmp/claude-0/s/972179347546/scratchpad/ch13_final`: `integrate_refs.py` (only the two known shared-address notes), `format_citations --check` 0 problems, `audit_references` no malformed citation or missing anchor, `check_doc_numbering` passes, `bookengine test -q -k 13` 262 passed, 3 failed (stub-chapter clarity and LaTeX caption tests of other chapters, as in round 2). The chapter YAML parses and its Python block runs. `docs/29_references.md` is unmodified in the real tree.
