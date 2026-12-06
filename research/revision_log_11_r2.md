# Revision log, Chapter 11, round 2

Date: 2026-12-04. Reports: critic = review_11_r2_critic.md (S1 to S8, C1 to C9); fcA and fcB = review_11_r2_factcheck_a/b.md; itarch = review_11_r2_itarch.md (R2-1, R2-2a to c, R2-3). MegaScale ablation checked by the writer in arXiv 2402.15627 v1 (Section 6.1, Table 3; the critic cited Section 6.2). Prose is 6,499 words (citations, tables and code stripped; caption and box included).

| Report | Number | Disposition | Explanation |
|---|---|---|---|
| critic | S1 | FIXED | Ablation read and entered (C11-E01, E02); Table 11.5 row, utilisation section, proposition 4, box and Summary restated: communication design moves MFU by several points in one builder's ablation (E4, 256 GPUs, own baseline, overlap is scheduling); gaps between reports not decomposed; "no source splits" withdrawn. |
| critic | S2 | FIXED | Opening, box and Summary say what is tested (fabric as binding constraint of leading deployments), give the generational datum (0.9, 1.8, 3 TB/s, 3.3 times), say the arithmetic comparison is in Chapters 4 to 6 and the present-limit part in Chapters 16 to 19, and that the generational test is not made here. |
| critic | S3 | FIXED | Carriage is *observable* (Meta, plus MLPerf submitters, parity claimed not compared); InfiniBand displacement is *speculation* with basis named; "one operator" now agrees with the MLPerf text; search scope stated. No operator report of another very large Ethernet cluster is in the sources; none proposed because none was verified. |
| critic | S4 | FIXED | 97 per cent moved to Table 11.5 with baseline (256 GPUs), model, range and E4; Summary cites the table. |
| critic | S5 | FIXED | Purpose and Summary say the test measures the fabric against the contract and is an input to, not a measurement of, the utilisation gap; the planning sentence deleted. |
| critic | S6 | FIXED | One defined term, "open Ethernet scale-up"; Summary and box restore the qualifier and state Tomahawk Ultra (vendor claim of shipping), Gaudi 3 (vendor protocol) and Helios (shipment not verified). |
| critic | S7 | FIXED | Optical scale-up at Google (TPU v4, E4) stated in the optics section and proposition 7; 20 kW marked unverified in the proposition; Google-side unknowns added. |
| critic | S8 | FIXED | Proposition 5 and the paragraph state throughput claims against own earlier designs and that neither report tests link speed; "tail" removed. |
| critic | C1 | CUT | The 1 per cent wall-clock derivation removed (ledger D20 marked dropped). |
| critic | C2 | FIXED | "9 to 18 for GB200, by NIC" in proposition 1 and Summary. |
| critic | C3 | FIXED | Dragonfly row says JUPITER and LEONARDO use Dragonfly+, which the 2008 model does not cover. |
| critic | C4 | FIXED | BXI v2 (100 Gb/s links, 2021 Top500 system) added to the Europe section; Summary no longer says "in development". |
| critic | C5 | FIXED | Edge LO to MM removed from the diagram. |
| critic | C6 | FIXED | Spread, concurrency and 5-minute defaults marked as the book's judgement; supplier fixes the software stack; contract states consequence of failure or waiver; 0.80 of a supplier figure flagged. |
| critic | C7 | FIXED | "Not to the network" removed; Meta's own reason quoted. |
| critic | C8 | FIXED | Unsourced "sourced separately" sentence deleted; "switched domains with a deployment or submission record" replaces the 72-only claim; The Register dated and not used as present status. |
| critic | C9 | FIXED | Box says "No bound on useful cluster size is shown". |
| fcA | 1 | FIXED | MI355X row gives 7 x 153 (white paper, direction not stated) and 7 x 144 (brochure, bidirectional). |
| fcA | 2 | FIXED | MI300X row quotes "full connectivity between eight GPUs in a ring"; "no switch" removed. |
| fcA | 3 | FIXED | Helios reworded: AMD lists UALink / UALoE as supported; sources do not show interoperability with UALink 1.0 silicon. |
| fcA | 4 | FIXED | "At those rates" replaces "single-switch access design". |
| fcA | 5 | FIXED | Ledger rows B15, B22, B24, A41, A53, B08 marked SUPERSEDED by D05, D04, D06, D08, D09, D07; grades of B13 to B22 and B35 set to E4. |
| fcA | 6 | FIXED | D19 now records the Makefile confirmation; D02 needs no change. |
| fcA | 7 | FIXED | Quantum-X800 row states "up to 10,368 NICs" as the datasheet's figure; ledger E06. |
| fcA | 8 | FIXED | See critic C7. |
| fcA | 9 | FIXED | 1144 changed to the canonical URL (verified by curl, sentence present); 1141 and 1120 kept and listed in open issues (canonical page lacks the quoted text; Intel's own copy is a later revision); numbering gaps left to `renumber_sources`. |
| fcB | 1 | FIXED | UALink 3.0 post quoted ("400G Data-Rate with Optics Support", "Optical Interconnects"), no date, no timeline; "years" and its label deleted; D12 corrected. |
| fcB | 2 | FIXED | Bibliography and Sources title of 1178 corrected. |
| fcB | 3 | FIXED | C25 now points to D10. |
| fcB | 4 | FIXED | "Controller IP and electrical signalling technology". |
| fcB | 5 | FIXED | MegaScale sentence: Section 4 states the figure for the recovery procedure, not tied to the run. |
| fcB | 6 | FIXED | Rows A47, A54, C50, C51, C63 marked DROPPED; source 1173 and C39 dropped too. |
| itarch | R2-1 | FIXED | Appendix A.11.2 keys renamed `note_flags` and `note_ceiling`; strict loader parses; `-N` Open MPI note and `-b 8` convention added. |
| itarch | R2-2a | FIXED | Edge label "if small". |
| itarch | R2-2b | FIXED | See critic C5; MM routes to GAP only. |
| itarch | R2-2c | FIXED | LU to GAP dotted; MegaScale box added and routed to GAP. PNG not rendered (lead). |
| itarch | R2-3 | FIXED | See critic S4. |
| writer | file edits | FIXED | `proposition_map_11.md`, `glossary_11.md` (adds open Ethernet scale-up, availability and efficiency; drops LPO), `claims_11.md` (slice E, SUPERSEDED and DROPPED markers), `open_issues_11_writer.md`, `bibliography_11.md` updated. |

Counts: {'FIXED': 37, 'CUT': 1, 'REJECTED': 0} over 38 rows (critic 17, fcA 9, fcB 6, itarch 5, writer 1). Partial items (fcA 9: URLs) are listed in `open_issues_11_writer.md`.
