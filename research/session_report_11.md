# Session report: Chapter 11, Interconnect: scale-up, scale-out and the fabric

Date: 2026-12-04. Branch `chapters/10-numerical-formats`. Not merged, no pull request.

## What was written
- `docs/11_interconnect.md`: eight propositions (scale-up versus scale-out tiers and the bandwidth gap; parallelism placement; collective cost and the worked all-reduce; measured utilisation and failures in published reports; fabric design and congestion; the Ethernet counter-position; optics; Europe and dependency), Table 11.1 and further tables, a practical guide "a fabric acceptance test" with a `fabric-acceptance` YAML, a Python helper, Nordvik and Hansa sections, Summary with T0 and T5 verdicts.
- `docs/images/diagram_11_interconnect.mmd` and `.png` (parallelism by tier, what limits each, and the open MFU-gap question; passes readability).
- Fragments: `claims_11.md` (slices A to E), `bibliography_11.md` (1101 to 1198), `glossary_11.md`, `appendix_a_11.md`, `tools_11.md`, `proposition_map_11.md`, `open_issues_11.md`, `open_issues_11_writer.md`; review trail `review_11_r1_*` to `r4_*`, `revision_log_11_r1..r4.md`.

## Word count
About 6,480 words by the body-paragraph metric; about 6,790 counting headings, box and caption. Ceiling 7,000.

## Rounds
Four full rounds plus a short final pass. Round 4: critic 0 substantive (5 cosmetic); fact-check 3 minor, fixed; IT-architect no mismatch (its one blocker, missing anchors in `29_references.md`, is the expected parallel state).

## Checks
As for Chapter 10: citations 0 problems; audit clean; numbering pass; diagrams readable; test suite 262 passed, 3 failed in other chapters' stubs and one engine test.

## Verdicts the chapter reaches (author's working conclusions, labelled)
T0 for L3: the fabric decides parallelism and domain size; the evidence that it is the binding constraint of leading deployments is mixed, because the builders' MFU gaps are not decomposed across reports (MegaScale's own ablation shows communication overlap worth +6.2 points, E4) and the 42 of 419 interruptions concern availability only. T5: dependency is shown at product level (no European scale-up fabric found; Bull BXI the only European product-level interconnect in the ledger, relying on third-party silicon per NET4EXA); effect on delivery or cost is not measured in the sources, so open. Ethernet displacing proprietary fabrics: scale-out parity is *observable* for one operator's workload; displacement and scale-up Ethernet are *expected* for the specifications and *speculation* for products.

## Unverified or open (details in `open_issues_11*.md`)
- UALink: no verified shipping product; the April 2025 release date of the 1.0 specification could not be confirmed (press release 404). AMD Helios and MI455X announced, shipment not verified. Rubin NVLink 6 bandwidth differs on two NVIDIA pages (3 and 3.6 TB/s); MI355X 153 against 144 GB/s; Trainium3 2 against 2.56 TB/s: both recorded.
- No measured NVLink-versus-Ethernet scale-up latency comparison found; no independent figure for the optics share of cluster power (vendor executive's 10 per cent, E5).
- Azure NCCL bus-bandwidth table read through a fetch tool; operator-run (E4), one message size; extrapolation to 140 GB is an assumption stated in the text.
- Llama 3 Table 5 is internally inconsistent (148 of 419 printed as 30.1 per cent); the chapter uses counts.
- Quantum-X shipping status, MareNostrum 5's fabric, OLMo and Together reports, PhotonDelta and imec not verified. CPO deployment of more than 10,000 GPUs rests on trade press (E5).
- Two bibliography URLs (1141, 1120) kept on a mirror or `.md` form because the canonical page lacks the quoted figures.

## For the integrators
- Duplicate sources with Chapter 10 (same address, different number): 1101, 1103, 1105, 1113, 1114, 1117, 1123, 1133, 1151, 1158 against Chapter 10 sources; `renumber_sources --apply` merges them.
- Label derivation: fragments use `Surname, et al. (Year)`; see the Chapter 10 report.
- Chapters 4 to 6 should give per-chip arithmetic growth per generation: Chapter 11's T0 text points to them for it. Chapter 20 owns export control and supply chain; Chapter 11 states only a pointer. Chapter 13 owns training parallelism details; Chapter 12 software lock-in.
- Nordvik and Hansa: Chapter 11 states Nordvik uses the scale-up domain of whatever its regional platform provides and a EuroHPC allocation; nothing is added to the profile.

## Glossary words
See `research/glossary_11.md`: scale-up domain, scale-out network, bus bandwidth, algorithm bandwidth, rail-optimised, packet spraying, optical circuit switch, co-packaged optics, linear pluggable optics.
