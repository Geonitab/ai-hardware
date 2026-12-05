# Open issues 10 (writer), 2026-12-04, revision 1

Items the writer left out, could not support from a ledger row, or wants the lead to check. The chapter is `docs/10_numerical_formats.md`.

## Profile facts the integrators must add to `docs/EXAMPLE_ORGANISATIONS.md` ("In this book") if they are to stay
1. Nordvik Region: the regional platform operator, not Nordvik, chooses the accelerator and states the formats (scenario fact of Chapter 10); Nordvik keeps a Swedish-language held-out set of case text inside its boundary.
2. Hansa Mutual: a supplier proposes moving the German colocation estate from FP8 to NVFP4 on a newer accelerator (scenario fact of Chapter 10); Hansa writes a duty to give notice of any change of format, engine or kernel into its supplier terms; only German slices are named in the book, with one slice per other production language left as a placeholder.
3. Roles: the chapter uses generic roles (model owner, platform engineer, validation function, service owner, compliance function). The Nordvik profile names a data protection officer and legal counsel but no compliance function; the Hansa profile names compliance. The profile was not edited.
4. Classification: the chapter does not classify any assistant as high-risk. The Hansa profile places life and health pricing under Annex III point 5(c); the claims assistant of the example is not placed there by the profile.

## Facts used that are not ledger rows
5. None known. Williams and Pope are C10-L01, C10-L02 and C10-F01; the AI Act search is C10-E13; the figures of the practical guide (z values, slice sizes, 3.7 points, 109 items) are the book's arithmetic, checked in Appendix A.10.3.

## Cut or left out in revision 1
6. **vLLM pull request 36799 (source 1091)** and the sentence on adoption of 2:4: cut. The page returned HTTP 403, fact-check B saw only the commit dates of 11, 17 and 18 March 2026 in the `.patch`, and the merge date and the "not widely used" wording remain unverified (ledger C10-D28, C10-D29). Source 1091 is no longer cited.
7. **Audited system-level energy-per-token results** (MLPerf power, continuous benchmarks) were not searched. The chapter says so. A search would be needed to cite one with its boundary.
8. **Prefill, FP8 against BF16 on one chip**: no ledger row. The Qin Table 5 row gives dense FP8 prefill (58.9 thousand tokens per second) only. The chapter gives Meta's up to 50 per cent (C10-C43, E4, different baseline) and states no chip-level ratio.
9. **Exact Llama 3.1 70B parameter count**: not in the ledger. The chapter uses the nominal 70 billion, states it, and says a one per cent difference moves the BF16 weights by 1.4 GB. The critic's and the IT architect's figure of about 70.6 billion is not used (model card not in the bibliography).
10. **KV-cache-only quality evidence**: none in the ledger. The chapter says so, and states that the FP8 cache figures are capacity arithmetic.
11. Dropped for length with their sources: the V100, H100 and other availability dates (Table 10.2 availability column), the low-precision training subsection (DeepSeek, Tseng), the Dettmers and Zettlemoyer 35,000-experiment sentence, the OPT-13B KV example. Sources no longer cited: 1003, 1021, 1024, 1031, 1034, 1037, 1040, 1047, 1050, 1066, 1091. The lead's `renumber_sources` will remove them.

## Statements the lead should check
12. **Rubin (resolved in round 2: per-GPU 50, 35 and 17.5 are on 1041, ledger C10-G01 and G02; INT8 is on 1027 only).** Table 10.2 shows the FP8 : BF16 cell as not comparable (the FP8 row is a training row) and 4-bit : FP8 as 2.0 (both training rows). The 50 and 35 PFLOPS per GPU are cited to the Vera Rubin NVL72 page (1041), which fact-check A did not open; fact-check A found 400 and 270 PFLOPS system figures (ratio 1.48) on the HGX NVL8 page (1027), now C10-F02. Please re-read 1041 for the per-GPU figures.
13. **Source 1081 venue**: the arXiv page shows no venue; the Sources entry says so. The bibliography fragment still says MLSys 2023.
14. **Source 1095**: "CEN/CENELEC JTC 21" removed from the Sources entry and from `bibliography_10.md`; the DIN Media page does not name it.
15. **Sources 1022 and 1063** (AWQ), 1027 and 1038, 1026 and 1035, 1059 and 1076, 1028 and 1049 are duplicate documents under two numbers; `renumber_sources` should merge them.
16. **1014 chart values**: the seven benchmarks behind "1 per cent or less" and the 25 and 50 times chart were not inspected by the fact-checker; the text sentences match.
17. **Labels.** *Expected*: P3109 standardisation in 2027 (author statement); MI455X Helios rack volume deployments in the second half of 2026 (AMD statement; not shown as shipped on 2026-12-04); application dates of 2 December 2027 and 2 August 2028 (decided instrument). *Speculation*: adoption of prEN 18229-2 (a publisher's planned date only). *Observable*: EN 18286:2026 reference published on 14 October 2026.
18. **Figure.** `docs/images/diagram_10_numerical_formats.png` is not rendered; the lead renders it from the redesigned `.mmd` (8 boxes, labels within 7 words and 45 characters).

## Revision 2
19. Word count: 6,486 words by the narrow method (body prose; headings, captions, the research-question box and tables excluded) and 7,207 by the wide method (those included; tables and code excluded). The lead should confirm with the repository's counter.
20. The Qin BF16 weight size (15.0 GiB) was read by the writer from the PDF text, not by a fact-checker (ledger C10-G03).
21. Profile facts: the Swedish held-out set and the notice duty are now marked "scenario fact of this chapter" in the text; the profile file is still not edited (lead's decision).
22. Diagram: `.mmd` step C text changed ("Native rate, or bytes only? Datasheet, E3") and the caption notes that the order is by evidence type; the PNG must be re-rendered by the lead.
23. Sources 1022 and 1063 (AWQ) remain duplicates for `renumber_sources`.
