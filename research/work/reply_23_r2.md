# Reply to critic and fact-check, Chapter 23, round 2

Final prose count: 6,997 words (headings, tables, code, citations and Sources excluded); 7,234 with citation labels counted. The critic's independent count was higher, so the lead's counter decides.

## Round-1 items marked PARTLY
3, 6, 7 done (verdict now one test; T3 and T5 restated only from the body; T2 given a status). 9 done (boundary names `it_at_ups`, `wall`, `meter` plus `gpu`, `system` mapped inside `it_at_ups`; Appendix A the same). 15 done (the three driver counts are dropped; cadence kept, cited to the bulletins' listing 2332). 19 done (3A090 and 4A090 stated to be United States numbers; Chapter 6 verified by the fact-check). 21 done (see N5). 22 partly: NIS 2, CRA and DORA text cut by about a third; the depreciation table stays until Chapter 21 exists, open issue 5 records that Chapter 21 must cite it. 26, 28 accepted as before. 31 done (serial comma applied to prose, lists, headings and tables). 34 partly: counted 6,997 by my count; lead to run the counter.

## New objections
- N1 done. CRA paragraph and conclusion: support-period, bill-of-materials and conformity duties from 11 December 2027 (Art 71(2)); earlier placements outside them unless substantially modified (Art 69(2)); Art 14 reporting applies since 11 September 2026 and reaches earlier placements (Art 69(3)), observable, same words as Chapter 22 row 22D-34. Art 69 read with `fetch_eu_law get cra --article 69`; ledger row 23D-59.
- N2 done. One four-part test (adversary, platform and mode including the Hopper multi-GPU exclusion, overhead measured and within a threshold the buyer sets in advance, verifier with an exit path); the text says no source sets a threshold and what to measure (throughput, time to first token, model-loading time, cost per million tokens); basis stated (vendor documents E3, reviewers' and vendor's TDX accounts, limited independent assurance); "defensible, not assured". Defined in the Answer in brief; rule 1 reworded; Summary the same.
- N3 done. Rule at Proposition 1 now states E5 for a benchmark preprint without confirmed venue and replication and that nothing is graded E1; Zhu and Wang E5; ledger rows 23C-16, 17, 19 regraded. Hu (Acme) and Gu (H100) stay E2: lead to decide (open issue 1).
- N4 done. T3 link argued in the facility conclusion; T2 "open"; T5 restated as two Critical flaws in ten months, not a rate, plus vendor remote services from secondary reports.
- N5 done. Each rung of the isolation rule names its residual risk; AMD partitions are said not to be ranked.
- N6 done (see N1 of the lead's list).
- C1 done. C2 see above. C3 done. C4 done. C5 done: basis is Art 17(1)(a) of Regulation 2021/821, row 23D-60. C6 done (counts dropped). C7 done: clause deleted; Proposition 7 reworded.

## Lead decisions
- Export: 3A501.a.16 and 4A507 given, 4A003.b as the older entry; ledger 23D-28 already corrected by the fact-checker. Appendix has no 4A003 text.
- TDX 2023: Google Project Zero post opened, row 23C-41, entry 2337 (number freed by removing BleepingComputer). The 2025 figure stays with Intel (2362).
- NVIDIA location verification: "opt-in, paid managed fleet-health and inventory service, not yet announced" (row 23B-44).
- E_IT at every UPS (EN 50600-4-2 category 1), chapter and appendix; row 23A-51.
- AMD: AMD-SB-3024 opened, row 23C-42, entry 2397 (number freed by removing the Microsoft water blog); "opened no Intel or AMD document" removed; no Intel document scoping TDX was found, and the text says so.
- Microsoft 10-K Sources entry now the SEC address and accession.
- Labels repaired by editing the author strings in `research/bibliography_23.md` and `docs/29_references.md` (NVIDIA, AMD, Hewlett Packard Enterprise, Llama Team, Meta AI, University of Toronto, Chandramouli and Hibbard, Alphabet, CoreWeave); `format_citations --check` reports 0 problems.
- Borderline sentences softened: the TEE.fail outcome is now "attestation weaknesses ... GPU reports not bound to a specific virtual machine"; the data paths stay generic; the CDI sentence keeps the bulletin's wording.
- Removed uncited entries 2337 and 2397 (old content); the numbers are reused for the two new sources above.

## Fact-check
All MISMATCH and NOT-IN-LEDGER items applied. Left as is: the "Chapter 6" pointer (verified).

Checks: `format_citations --check`, `audit_references` (no cited source lacks an anchor), `validate_heading_capitalization`, `validate_figure_captions` pass; both YAML blocks and the appendix parse; `bookengine test -q` fails only on stub chapters and a LaTeX filter test.
