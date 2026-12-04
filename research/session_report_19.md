# Session report: Chapter 19, Heat reuse and efficiency (2026-12-04)

Branch `chapters/18-energy-supply` (shared with Chapter 18). Not merged, no pull request.

## What was written
- `docs/19_heat_reuse_and_efficiency.md`: about 6,900 words of prose (outside tables, code, Sources); seven numbered propositions, a dated case table separating delivered from planned from "could", a worked example (20 MW IT hall at PUE 1.2 against a 300 GWh network, with seasonal and price sensitivities), a YAML artefact (37 lines), a practical guide, usage-mode table, Nordvik and Hansa subsection, Summary.
- `docs/images/diagram_19_heat_reuse.mmd` and `.png` (readability check passes).
- Fragments: `claims_19_a.md` to `claims_19_d.md` (about 150 rows), `bibliography_19_a.md` to `_d.md` (1901 to 1988), `glossary_19.md`, `tools_19.md`, `appendix_a_19.md` (script reproduces every number), `open_issues_19.md`.
- Review trail: `critic_19_r1.md` to `r3`, `factcheck_19_r1.md` to `r3`.

## Rounds
Three full rounds plus a closing pass and editor pass. Round 3 critic: no substantive objection. Round 3 fact-check: two minor items, fixed.

## T4 (kept honest)
Wording in the opening, answer in brief, T4 section and Summary is identical. Sink: open (consistent with cases, untested). Heat production of a district falls where a network takes the heat: supported (one quantified delivered case, Stockholm, plus identity). Own electricity demand: not shown to fall; the heat pump adds 22 to 27 per cent to delivered heat (catalogue and model values); net effect depends on an unmeasured cooling-side saving. Primary energy and emissions are not computed: open. The worked example is illustration, not evidence.

## Unverified or weak items (details in open_issues_19.md)
- The Delegated Regulation rating scheme C(2026) 3472 is described as transmitted and not yet law; sources call it both proposed and adopted. Prop. 2026/27:20 (Sweden) is a proposal; Drucksache 21/8027 (Germany) is pending.
- No verified return temperature for direct-to-chip systems, no monthly absorption profile, no Swedish network temperatures; ASHRAE and OCP primary texts and the ISO 30134 equations were not opened (ERE formula from a secondary review).
- The Sitra Mäntsälä page (published 18 October 2019) is E5; Odense, Telia, Stockholm and Mäntsälä figures conflict across sources and are quoted with attribution.
- No Uptime, Eurostat or JRC share of reuse beyond the Commission's 1.8 and 1.9 per cent.
- Transposition deadline of the EED not stated (no ledger row); Patterson et al. year 2013 per Crossref.

## For the integrators
- Duplicate addresses with Chapter 18 entries (renumber_sources will merge): 1914=1890, 1915=1831, 1916=1801, 1918=1803, 1976=1880. Some undated organisation entries produce labels such as "Name, n.d."
- `appendix_a_19.md` (A.19.1, A.19.2) goes to Chapter 28.
- Chapter 25 sets Nordvik's network distance and temperature; Chapter 19 states neither. Chapter 16 owns the coolant temperature classes; Chapter 19 keeps only what T4 needs. Chapter 22 owns the rating-scheme detail.
- Ledger grade corrections were applied (C19-B03 and B04 to E4, B19 to E5, C10 to E3).

## Glossary words
PUE, WUE, CUE, ERE, ERF, REF, ITUE, waste heat, heat pump, COP, prima värme, supply and return temperature.
