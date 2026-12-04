# Session report: Chapters 22 and 23 (*AI Hardware*, Book 17)

Date: 2026-12-04. Branch: `chapters/22-law-regulation-and-reporting`. Covers both owned chapters; `research/session_report_23.md` points here.

## What was written

| File | Prose words (stripped counter) | Ceiling |
|---|---|---|
| `docs/22_law_regulation_and_reporting.md` | 6,822 | 7,000 |
| `docs/23_operating_securing_and_retiring.md` | 6,995 | 7,000 |

The counter strips code blocks, table rows, the Sources section and citation labels; it counts headings and the research-question box. Counters that keep the labels give about 7,200 for Chapter 23. The integrators should run the engine's counter and decide which rule governs; Chapter 23 has no headroom.

Diagrams: `docs/images/diagram_22_obligation_map.mmd` and `.png` (10 boxes), `docs/images/diagram_23_operating_lifecycle.mmd` and `.png` (12 boxes: six stages and six controls; the brief had ten stages). Readability, branding and caption checks pass.

Artefacts (YAML, all parse with PyYAML; chapter blocks under 60 lines; long versions in the appendix files): Chapter 22 data-centre disclosure record (DCDR) and obligation registers; Chapter 23 token-ledger metrics definition and the retirement record. `research/appendix_a_22.md` also holds the threshold-estimator script, run and recomputed by the IT architect.

Deliverables: `research/claims_22.md` (about 190 rows), `research/claims_23.md` (about 210 rows), `research/bibliography_22.md` (50 entries, 2201 to 2298), `research/bibliography_23.md` (99 entries, all cited, range 2301 to 2399 full), `research/glossary_22.md` (11 terms), `research/glossary_23.md` (19 terms), `research/tools_22.md`, `research/tools_23.md`, `research/appendix_a_22.md`, `research/appendix_a_23.md`, `research/open_issues_22.md` and `research/open_issues_23.md`. Working files (reviews, replies, briefs) are in `research/work/`.

## Rounds

Round 1: eight researchers opened primary sources and wrote the ledgers; two writers drafted; critic, fact-check, IT-architect, two graphic designers. Round 2 revision, then editors, round 3 (critic, fact-check, IT-architect) and a final revision, then a closing verification (`research/work/closing_check.md`). Three full rounds of critic, fact-check and revision were completed, plus the editor pass.

## Verdicts the chapters reach (for Chapter 26 and the integrators)

- Chapter 22: **T3** open for both the reporting clock and permitting; **T4** open (the waste-heat duty is conditional and the Swedish bill narrower than the Commission's wider reading; the text does not settle which reading the Directive supports); **T5** open. No instrument measures per token, per FLOP or per inference; the token ledger is voluntary disclosure.
- Chapter 23: confidential computing on accelerators is judged by one four-part test (adversary, supported platform and mode, overhead within a buyer-set threshold, verifier with an exit path), verdict "defensible, not assured"; no source sets an overhead threshold. **T3** operating half weakly supported, replacement cycle open; **T5** supported only for the documented dependence at the container toolkit, open at attestation and for AMD (no AMD advisory was reachable; see the chapter Summary for the exact wording).

## Unverified or open (full lists in the open-issues files)

- AMD security bulletins: HTTP 503 throughout, apart from AMD-SB-3024 opened in the last round. No AMD advisory facts are stated.
- Official German EnEfG text (only a mirror), Denmark, the JRC Code of Conduct page, the Commission's two technical reports, Svenska kraftnät queue reform, a 2025/26 Swedish data-centre tax change, WEEE revision status, RoHS exemptions, ESRS datapoint counts.
- Swedish bills Prop. 2026/27:20 and 21 are before the Riksdag (motions close 2026-12-09); the rating act C(2026) 3472 was adopted 2026-09-21, no objection or Official Journal publication found. Status is as of 2026-12-04 and will move.
- Preprints (Hu, Wang, Zhu and later) are graded E5 unless peer-reviewed; the "abstract only" cases are marked. No inference-fleet failure data and no wall-level joules per token for an operating fleet were found.
- Quotes taken from pages read through a summarising fetch tool are marked `[web]` in the ledgers and need one re-check on the page before print.

## Things the integrators and other chapters must know

1. **Brief corrections.** EED: the data-centre reporting duty and database are in Article 12, but the rating scheme and sustainability indicators are in Article 33(3) and Delegated Regulation 2024/1364; the heat-reuse duty is Article 26(6) with the assessment in 26(7); transposition is Article 36. The EU export-control Annex I has no 3A090 or 4A090 entries (those are US numbers); the EU entries that can reach accelerators are 3A501.a.16 and 4A507. Annex XI of the AI Act asks for documentation of training compute and "known or estimated energy consumption", to the authorities on request, not public reporting; no delegated act has changed the 10^25 FLOP presumption.
2. **Dates (as of 2026-12-04).** AI omnibus Regulation (EU) 2026/1744 in force 2026-07-27: general-purpose AI dates unchanged (obligations from 2025-08-02, Commission enforcement and fines from 2026-08-02, older models by 2027-08-02); high-risk moved to 2027-12-02 and 2028-08-02. CSRD Omnibus Directive (EU) 2026/470 in force 2026-03-18 (more than 1,000 employees and EUR 450 million turnover; transposition by 2027-03-19). CRA Article 14 reporting applies from 2026-09-11 and, under Article 69(3), reaches earlier placements; main obligations from 2027-12-11. Swedish Cybersäkerhetslag (2025:1506) in force 2026-01-15; PTS supervises digital infrastructure until 2026-12-31, then Digitaliseringsmyndigheten. Cloud and AI Development Act is a proposal (COM(2026) 502 final, 2026-06-03), no Council general approach.
3. **Chapter 19 (heat reuse)** should use the Chapter 22 reading of Article 26(6) and (7) and the Swedish bill (Prop. 2026/27:20, 4 a § in lagen (2014:268), proposed in force 2027-04-01); Chapter 22 does not repeat the physics or the district-heating cases.
4. **Chapter 17 (establishing a data centre)**: Ellagen connection rules are in 4 kap., not 3 kap.; the statute has no queue rule and no data-centre rule; Miljöprövningsförordningen has no data-centre entry (combustion thresholds in 21 kap. 8 to 11 §§, cooling plants notifiable above 10 MW in 21 kap. 16 §).
5. **Chapter 21 (economics)** owns depreciation. Chapter 23 carries a six-filer table of disclosed useful lives as accounting estimates (Alphabet six years, Microsoft two to six, Oracle six, CoreWeave six, Amazon five for a subset, Meta 5.5); Chapter 21 may replace it with a pointer.
6. **Chapter 2** defines the token ledger; Chapter 23's metrics block maps each term to a metric, a boundary and a definition source, and states that no operating source gives wall-level joules per token. Boundary vocabulary used in both chapters: `it_at_ups`, `wall`, `meter`.
7. **Chapter 1 / Chapter 26.** Chapter 22's T4 wording differs from the electricity half of the Chapter 1 refuter; reconcile when Chapter 1 is written. Cross-references to Chapters 2, 15, 16, 18, 19, 21, 24 and 25 are unchecked until those chapters exist.
8. **Shared files (not edited by me).** `docs/EXAMPLE_ORGANISATIONS.md` needs: the identifiers DCDR-NR-2201 (Nordvik disclosure record; the chapter's own illustrative format), RDR-HM-2301 (Hansa retirement record) and TKL-HM-2301; Nordvik's design case (assumed 1,200 kW installed IT power, 1.8 MW rated energy input, first full reporting year 2027); the 1,000 H100-hour fine-tune; Hansa's hypothetical 512 accelerators for 90 days (about 2.0 x 10^24 FLOP) and its German colocation retirement scenario; Nordvik's shared GPU service under Cybersäkerhetslag; roles not in the profile (platform operations lead, asset manager, facility operator, facility manager, platform owner, information security, finance); and Chapter 22 in the "Where each fact appears" row for Nordvik's demand. Chapters 24 and 25 should adopt or replace the Nordvik site assumptions. Ownership of the obligation registers (shared with Chapters 19, 23 and 25) is open.
9. **Bibliography.** `docs/29_references.md` was restored and not committed. The integrators run `python3 research/integrate_refs.py`. Entry 2375 uses "Chandramouli & Hibbard" because the engine's label derivation garbles an "and" form. The Microsoft 10-K entry now carries the SEC address (verified by the fact-check). Sweden's Prop. 2026/27:20, 21 and the rating act need a status check before release.
10. **Glossary words wanted:** installed IT power demand, total rated energy input, cumulative training compute, compute presumption, data-centre rating label, product with digital elements, goodput, silent data corruption, attestation, isolation ladder, statement of volatility, cryptographic erase.
