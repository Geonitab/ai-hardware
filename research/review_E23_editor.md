# Editor review: docs/23_operating_securing_and_retiring.md (branch fix/E)

Scope: STYLE_GUIDE.md checks. Chapter not edited. `bookengine` is not installed in this session, so `format_citations --check` and `bookengine test` were not run; the citation findings below are from reading and grep.

## Passed
- No em-dashes or en-dashes anywhere in the chapter.
- No American spellings found in prose (hits are titles of cited works, e.g. "Modeling", "Analyzing", "Organization", "Center", which are correct as given).
- Figure 23.1 caption (line 11) has the form `*Figure N.M: ... Illustrative: ...*`. No other figures.
- No marketing language found. No anthropomorphism of models found. "Decide(s)" (lines 200, 204, 207, 312, 334) always refers to people or roles, not systems.
- Future statements at lines 28, 170, 176, 259 and 397 carry *expected* or *speculation*.

## Corrections (line numbers refer to the current file)

### Citation format
1. Lines 184, 194, 220, 221, 222, 223 (also 240, 242 and 273-476 in the Sources list): labels `[1248, NVIDIA (n.d.), n.d.]`, `[1249 ...]`, `[1260 ...]`, `[1261 ...]`, `[1272 ...]` and `[1262, AMD (n.d.), n.d.]`, `[1274, Hewlett Packard Enterprise (n.d.), n.d.]` are wrong. The style guide form is `NVIDIA, n.d.`. Cause: the bibliography entries in 29_references.md (e.g. line 1265, source 1248; line 1291, source 1274) write `NVIDIA (n.d.).`, so the author label is derived as "NVIDIA (n.d.)". Fix the entries to the `Author (Year)` pattern with n.d. handled as the tooling expects, then run `format_citations --fix`.
2. Line 479 and the in-text citation at line 235: label `[1270, Chandramouli & R. and Hibbard, 2025]` is malformed. Three authors or fewer rule: two authors give `Chandramouli & Hibbard`. The "R." is the author's initial leaking into the label. Correct the bibliography entry (surname "Chandramouli, R.") and re-derive.
3. Line 154: `([1223...]) ([1225...]), ([1226...])` has a stray comma between adjacent citations. Use a consistent separator (space only, or a semicolon inside one pair is not allowed by the guide, so space only).
4. Line 190: `... at a fixed request rate, ([1252, Wang et al., 2026](...))` has a comma before the citation. Delete the comma.
5. Line 192: `([1258...]) ([1257...]), ([1256...])` mixed separators. Use spaces only.
6. Line 156: `([1241...]) ([1242...])` is fine; line 170, 198 and 268 adjacent pairs are fine.
7. Sources list, entries 87 (line 487): "Book 15" is correct but the entry is the only one that names a book number; keep as is unless the bibliography does the same elsewhere.

### First-use introductions (STYLE_GUIDE, Terminology)
8. Line 18: "NIS 2", "the Cyber Resilience Act" and "DORA" are used before the instruments are introduced with their numbers. The first full citation comes only at lines 168, 170 and 172. Either introduce at first use ("Directive (EU) 2022/2555 (NIS 2)") or state that Chapter 22 introduced them.
9. Line 186: "AI Act Article 55(1)(d)" without introducing Regulation (EU) 2024/1689 in this chapter. Add on first use.
10. Line 168 onward: "Article 21(2)" and so on are cited without "NIS 2" repeated in places (line 154 table uses "NIS 2 Art 21(2)(e)"). The guide writes "Article", not "Art". Replace "Art" with "Article" in table cells at lines 154, 155, 156, 157, 158 and in YAML comments only if they are prose (comments at lines 336-338, 366, 373-376 are code comments and may stay).

### Future statements without a label
11. Line 168: "though a later one may exist" is a statement about the future. Label it or recast as present uncertainty ("none was found as of 2026-12-05").
12. Line 186: "so the near-zero figure may not carry to heavier load (the book's reading)" is a projection. Add *speculation* or recast as a limit of the data.
13. Line 274: "a tendency to disconnect in minor disturbances that may potentially remove several gigawatts" is an ENTSO-E projection. Label it *expected* or *speculation* on ENTSO-E's basis.
14. Line 326: "retires one tranche ... in 2027" sits inside a labelled illustrative example (line 324), so no change needed; line 398 (Chapter 25 sizing) likewise.

### Evidence grading and consistency
15. Line 30 defines E2 to E5 only. Line 186 then grades a preprint as "E1 as a measurement under a described method", which contradicts the rule and the grading of other preprints (line 190 uses no grade; line 190 "E2, abstract only" for another study). Use one rule for preprints or add E1 to line 30. This is for the author.
16. Lines 72 and 172 give different "as of" dates (2026-12-04 and 2026-12-05) for verification statements; line 84 versions the metrics block 2026-12-04. Align to one date or explain.
17. Line 389: "compute used by entities outside the Union, under export-control review, is subject to the resale check" is unclear and does not follow from the preceding clause about Hansa Mutual's exposure. Rewrite for the author's intent.

### Minor style
18. Line 3: the sentence "It concerns the **token ledger** in operation (...), the evidence grades **E1** to **E5**, and the **binding constraint** ... It tests **T3** ..." repeats "It" for five items; consider splitting. Not an error.
19. Line 164: the quotation "There is no kill switch" and "new, untested, and potentially infeasible" use straight quotation marks inside a source quotation; the serial comma inside the second quotation is the source's own and is retained correctly.
20. Prose mixes "per cent" (lines 26, 64, 186, 190, 229, 395) with "%" in tables (lines 34 to 37, 53 to 56, 259 to 262); tables are acceptable, but line 31 area text at line 26 "58.7 per cent" and table-adjacent prose should stay in "per cent". No change required.

## Left for the author
Items 1 and 2 (bibliography entries), 15 (evidence-grade rule), 16 (as-of dates), 17 (line 389 meaning), and the label choices in 11 to 13.
