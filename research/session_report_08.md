# Session report: Chapters 8 and 9 and the Part III introduction

Date: 2026-12-04. Branch `chapters/08-beyond-digital-silicon` (from `claude/affectionate-cannon-2lx2zq`). Nothing pushed to `main` or the integration branch; no pull request.

## What was written

| File | Content | Prose words (excluding tables, code, citations, Sources) |
|---|---|---|
| `docs/08_beyond_digital_silicon.md` | Chapter 8, six numbered propositions, Tables 8.1 to 8.4, worked example, readiness register (YAML), practical guide, usage modes, Nordvik and Hansa | about 5,320 |
| `docs/09_memory.md` | Chapter 9, seven numbered propositions, Tables 9.1 to 9.8, KV-cache worked sizing, memory budget model (YAML), practical guide, usage modes, Nordvik and Hansa | about 6,010 (ceiling 7,000) |
| `docs/part_iii_memory_numbers_networks.md` | Part III introduction | 472 |
| `docs/images/diagram_08_beyond_silicon.{mmd,png}`, `diagram_09_memory.{mmd,png}` | Figures 8.1 and 9.1 | readability check passes |

Fragments: `research/claims_08_a.md`, `claims_08_b.md`, `claims_09_a.md`, `claims_09_b.md` (the claims ledgers; the plan names `claims_08.md` and `claims_09.md`, and the integrators can concatenate each pair); `bibliography_08_a.md`, `_08_b.md` (sources 801 to 866), `bibliography_09_a.md`, `_09_b.md` (sources 901 to 978); `glossary_08.md`, `glossary_09.md`; `tools_08.md`, `tools_09.md`; `appendix_a_08.md`, `appendix_a_09.md`; `open_issues_08.md`, `open_issues_09.md`. Review records: `critic_*`, `factcheck_*`, `revision_*`, `editor_*` per round.

## Rounds

- Chapter 9: critic rounds 1 to 3 (23, 12, 7 objections), fact-check rounds 1 to 3, editor pass after round 1, revisions after rounds 1 and 2, final fixes after round 3. The round 3 critic left two small Summary objections; both were fixed and the fact-check findings applied (blog 839 does not say "shipping"; Horowitz quotation). No fresh critic pass was run after those final edits, so the stop rule's "no substantive objection" condition is met by the round 3 report plus those fixes, not by a fourth pass.
- Chapter 8: critic rounds 1 to 4 (22, 14, 7, 8 objections), fact-check rounds 1 to 3 and a round 4 closing review that re-opened the new sources; editor pass after round 1; revisions after rounds 1 to 4. The round 4 critic found no fact mismatch and three small substantive objections, all fixed afterwards. No fifth pass was run.
- Neither chapter received a second editor pass after the later revisions. The integrators should run the language checks once more.

## Checks run (in a throwaway worktree with the fragments merged)

`integrate_refs.py` 0 problems; `format_citations --check` 0 problems; `audit_references` 0 malformed citations and 0 missing anchors; diagram readability passes; numbering passes; every YAML block parses. `bookengine test -q`: 3 failures, in `test_book_filter` (LaTeX) and `test_clarity` (minimum content length and paragraphs), which concern the whole book and the stub chapters. `check_mermaid_diagrams` reports divergence only for the Chapter 1 and 2 PNGs, which are not mine. `fetch_eu_law` could not be run from the sub-agents; the one legal statement (Chips Act objective, Chapter 9) was read from the Official Journal text through Cellar by a researcher. `docs/29_references.md` was restored before every commit.

## Unverified items (details in `open_issues_08.md` and `open_issues_09.md`)

- JEDEC primary pages (jedec.org returned 403): HBM figures rest on trade-press copies of the press releases, labelled as such. Wulf and McKee (1995) was not opened and is not cited.
- NVIDIA Rubin: three status wordings and two bandwidth figures across NVIDIA's own pages; no delivery count. The chapter states each source and its date and draws no inference.
- No MLPerf Inference or other E1 result was found for any in-memory, analogue, photonic or neuromorphic approach, or for a 70B-class model at long context. The Nature Photonics review body (source 831) was not readable; only its abstract is used. The d-Matrix release was blocked on the last check; its wording stands on an earlier read.
- Not used as fact: Samsung HBM-PIM, the SpiNNcloud rebrand, Mythic funding, EnCharge's own release, Axelera datasheets, Chips JU neuromorphic call, Human Brain Project end date, SynSense specifications, "96 logical qubits", Snowcap, Vaire and Ayar Labs status.
- Llama 3.1 405B configuration was gated; its sizing inputs come from the Llama 3 paper.

## For the integrators

1. **Uncited bibliography entries**: sources 903, 904, 920, 930, 937, 939, 946 and 966 are in the fragments and in ledger rows but are not cited in either chapter. Drop them (or cite them) at renumbering.
2. **Cross-use**: Chapter 9 cites source 839 (NVIDIA blog, 2026-07-21) from Chapter 8's range, because Chapter 9's own entry would have duplicated its address. Chapter 9 also cites source 2 (*AI Governance*) for the three labels.
3. **Ledger file names**: the brief names `claims_08.md` and `claims_09.md`; the sessions kept two files each (`_a`, `_b`).
4. **Shared files**: no change to a shared file is needed. A fact for `docs/EXAMPLE_ORGANISATIONS.md` was not needed; both chapters use the profiles as they stand and mark the examples illustrative. Chapter 9 uses `HWD-NR-0901`; Chapter 8 uses `HWD-NR-0801` style identifiers.
5. **Definitions to align with other chapters**: Chapter 8 defines "stated as shipped" (a dated vendor statement that a part ships, is commercially available or is in volume production) and uses "readiness" classes research, demonstrator, limited product and product; it does not use the plan's wording "technology-readiness level". Chapter 9 uses "specification" for E3 and "vendor-reported" for E4 and describes the sizing as the book's own estimate (E5). Chapter 15 and Chapter 20 should not repeat the HBM share figures of Chapter 9, which are DRAM shares (TrendForce, E5), not HBM shares.
6. **Conflicts with another chapter's brief**: none found. Chapter 9 leaves precision to Chapter 10, interconnect to Chapter 11 and HBM supply detail to Chapter 20, and cross-refers to each.
7. **Part III introduction** was written from the plan's briefs for Chapters 10 to 12, which were not available; its one-line descriptions of those chapters should be checked against the finished chapters.

## Glossary words

The lines are in `research/glossary_08.md` (17 terms: in-memory computing and its analogue and digital forms, processing in memory, weight-stationary, TOPS/W, chip-sustained, neuromorphic computing, spiking neural network, co-packaged optics, photonic compute, mean time between incidents, physical and logical qubit, dequantisation, QRAM, readiness class, post-silicon watch list) and `research/glossary_09.md` (13 terms: HBM, memory wall, memory tier and tiering, full-read time, KV bytes per token, grouped-query and multi-head latent attention, prefix reuse, CXL, stranded memory, operating point, JEDEC). The definition of "stated as shipped" sits in the text of Chapter 8, not in the glossary file.

## Artefacts

Chapter 8: a readiness register for a watch list of post-silicon technologies, with review triggers (YAML). Chapter 9: a memory budget model for one serving node (YAML) and the KV-cache sizing arithmetic, recomputed by the critic in rounds 2 and 3.
