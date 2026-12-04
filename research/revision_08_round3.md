# Revision, Chapter 8, round 3

Date: 2026-12-04. Inputs: `research/critic_08_round3.md`, `research/factcheck_08_round3.md`. Prose after revision: 5,292 words (tables, code and Sources excluded, citation links excluded; round 2: 5,274), by the same counting. New ledger rows: C8A-62 to 65, C8B-58 to 62. New bibliography entry: 866. Checks run: `integrate_refs.py` (0 problems), `format_citations --check` (0), `audit_references` (no malformed citations), `validate_diagram_readability` (pass), `bookengine test -q -k "standard_format or url_references_format"` (pass in the merged copy); the full suite fails only in other chapters' stubs. Both YAML blocks parse (7 entries each).

| Id | Verdict | Resolution |
|---|---|---|
| Critic 1 (substantive, "offered") | Fixed | "Offered" is removed as a defined term. "Stated as shipped" is defined once (a dated vendor statement that the part ships or is in volume production; evaluation kit, early access, proof of concept or pilot do not count), and "limited product" is redefined as restricted terms (pilot, kit, proof of concept, early access, priority customers, one secondary source). Answer in brief, Table 8.1, Table 8.2, Table 8.4 ("on sale"), modes table, Nordvik text and Summary use the terms consistently. The definition says the test was applied to the pages read and tests wording, not delivery. Axelera is no longer counted (description only, no shipment statement read); d-Matrix is counted on its shipping statement. |
| Critic 2 (substantive, labels) | Fixed | Chalmers aim labelled *speculation* in place, with a new Table 8.3 row; Lightmatter 2027, Marvell fiscal 2028 and Euro-Q-Exa dates labelled *expected* in place; SOL "autumn 2026" marked as past and unverified. |
| Critic 3 (substantive, Table 8.4 frame) | Fixed | M0 is stated as a default for hosted decoder inference that the buyer replaces with its own model class. M2 no longer includes neuromorphic. New row M6 for edge neuromorphic and in-memory parts (W5): joules per inference and latency at a stated sensor task, device boundary, equal accuracy, E1 or E2 against a conventional microcontroller or NPU, at least 2 times lower, orderable by 2028-12-31. The text says the absence of a match for edge parts follows from the evidence, not the frame. YAML W-05 and Appendix A updated. |
| Critic 4 (T5 value, T2) | Fixed | T5 "open (not tested)"; T2 named as partly supported, not tested. |
| Critic 5 (Summary thresholds) | Fixed | "Mine, not drawn from any source", with the one-line reasons kept. |
| Critic 6 (Corsair merge) | Fixed | "2 to 5 times speedup (interactivity-optimised), up to 10 times (energy-optimised)" in Table 8.1 and prose. |
| Critic 7 (Corsair row label) | Fixed | Label reads *observable* as a statement, vendor-reported (E4), the shipment itself undocumented. |
| Fact-check A10 (Q.ANT tags) | Fixed | Both tags and the line "Available as proof of concept" quoted exactly, graded E4 vendor statement; trade-press 2H 2027 note added; Q.ANT not counted as stated as shipped (C8A-62). P15 follows. |
| A07 (LRZ report) | Fixed | Live Zenodo record and PDF abstract read; added as source 866 with ledger row C8B-58; body not read in full, said so; Q.ANT co-author named. "Not located" removed from the chapter. |
| T11 (Innatera) | Fixed | Delft per the release (C8A-63). |
| A04 (Mythic alt text) | Fixed | Full alt text quoted, "Vanguard" menu entry noted, "only dated trace of a later part" (C8A-64). |
| P14 (*AI Export Control* Chapter 8) | Fixed | Described from the live chapter (C8B-59). |
| A02, A18, A19 | Fixed | d-Matrix restatement of the test noted; "can open the door" and "believe ... could" wording in text and Table 8.3 (C8B-60, 61). |
| A21 | Kept | Hedge retained as the checker proposed. |
| Bibliography | Fixed | The Aaronson address is now a markdown link in the fragment; the merged copy passes the URL-format test. Source 835's link in the chapter is well formed. |

No objection was rejected. Not done: the body of the LRZ report was not read in full.

## Round 4

Date: 2026-12-04. Input: `research/critic_08_round4.md`. Prose after revision: about 5,335 words by the round 3 counting (5,349 by a stricter script), under the 5,350 ceiling. New ledger rows: C8A-66, C8B-63. Checks: `integrate_refs.py` (0 problems), `format_citations --check` (0), `audit_references` (no missing anchors), `check_mermaid_diagrams` and `validate_diagram_readability` (pass; the diagram source is unchanged, so only the caption changed), `bookengine test -q -k "standard_format or url_references_format"` (pass); `docs/29_references.md` restored. Both YAML blocks parse (7 entries each).

| Id | Verdict | Resolution |
|---|---|---|
| S1 | Fixed | Definition widened to "ships, is commercially available or is in volume production"; Innatera's release passes, its page of 2026-12-04 ("now open to early adopters") is noted; Answer in brief, Summary and Mode 0 row name Innatera (one part) in place of "neuromorphic microcontrollers"/"parts"; Table 8.1 row updated. |
| S2 | Fixed | Sentence added: "Stated as shipped" describes the evidence, not a class. Figure 8.1 caption aligned (graphite: limited product stated as shipped; copper: demonstrator or other limited product); the .mmd has no legend text, so source and PNG are unchanged. EnCharge reclassed limited product (early access); Axelera, Euro-Q-Exa and SOL reclassed demonstrator. Register W-04 moved to limited_product (EnCharge, Mythic), chapter and Appendix A. |
| S3 | Fixed | Q.ANT 2H 2027 labelled *expected* in place (attributed, unconfirmed), added to the Table 8.2 row and as a Table 8.3 row. |
| C1 | Fixed | "NVIDIA is the one vendor stating volume with named adopters"; d-Matrix without named customers. |
| C2 | Fixed | Answer in brief: answered for vendor statements, open for European ordering. |
| C3 | Fixed | Table 8.2 Q.ANT grade is E4 throughout (tags, LRZ news page, report), as the ledger grades them; the E5 is removed. |
| C4 | Fixed | LRZ belief labelled *speculation*, IBM 2029 labelled *expected* in place. |
| C5 | Fixed | The report's conclusion that the results "support further investigation" added. |

To offset the additions, about 140 words were trimmed from other prose without removing any claim. Not done: the d-Matrix release could not be re-opened (Cloudflare).
