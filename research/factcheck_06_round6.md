# Fact-check, Chapter 6, round 6 (2026-12-04)

Chapter: `docs/06_dataflow_wafer_scale_and_fpgas.md` at HEAD (db31b95, "Editorial pass, Chapter 6", 355 lines). Text compared: `git diff fbe728a db31b95` (the round-4 text that round 5 checked, against HEAD, which includes the round-5 revision 1b847a5 and the editorial pass). Ledger `research/claims_06.md` (6Z-20 to 6Z-22 read). The chapter was not edited.

## Method
Re-opened live on 2026-12-04: 616 (SEC exhibit, curl), 698 (groq.com), 682 (embedded data, curl), 645 (arXiv PDF, pdftotext). 615 and 618 not re-opened (unchanged claims, round 5 reading stands). Arithmetic recomputed in Python.

## Rows
| ID | Location | Claim | Result | Evidence |
|---|---|---|---|---|
| R01 | L154 | "USD 0.76 against CoreWeave's USD 0.0727, about 10 times" | MATCH | 682 data: Cerebras costPerTask 0.7580, CoreWeave 0.07274 (page text "$0.0727"); 0.758 / 0.0727 = 10.4; Cerebras is the highest of the 11 distinct values, CoreWeave the lowest; Table 6.3 header already USD |
| R02 | L154 | "3.3 times SambaNova's plain mean of four workloads, 418" | MATCH | 1,399.38 / 418.0 = 3.348 (round-5 B11 corrected); 3.7 headline: 3.737 |
| R03 | L209 | 700 gross MW "for delivery by end of 2027", USD 26.1 bn RPO, Norway/Finland contracts | MATCH | 616 live: "Secured 700 gross megawatts of data center capacity for delivery by the end of 2027"; "$26.1 billion in remaining performance obligations as of September 30, 2026" |
| R04 | L209 | Reworded: filings "state neither what has been delivered nor whether capacity is system or facility power" | MATCH | Same content as round-5 A08 (615); no statement of either found then |
| R05 | L237 | Cerebras: release says it "expands Cerebras' European capacity"; "no European customer is named" | MATCH | 616 live: "Signed contracts for additional capacity in Norway and Finland. This expands Cerebras' European capacity and supports long-term cloud inference demand."; no customer named; dateline November 12, 2026 |
| R06 | L237 | Groq Helsinki, July 2025, "in collaboration with Equinix", size not stated, director calls Finland "a standout choice for hosting this new capacity" | MATCH | 698 live: dateline July 6, 2025; "in collaboration with Equinix"; quote verbatim from Regina Donato Dahlstrom, Managing Director for the Nordics at Equinix; no size. "whose director" follows "Equinix" in the quotation, so the antecedent is readable |
| R07 | L64 | "eight H100 hold at most about 15 such users" | MATCH | 8 x 80 = 640 GB; 640 - 140 = 500 GB; 500 / 32.77 = 15.3 |
| R08 | L72 (6Z-22) | 4 x 62.5 PFLOPS = 250 PFLOPS; 1.4e11 ops/token; about 1.8 million tokens/s | MATCH | 250e15 / 1.4e11 = 1.786e6 (sparse 3.57e6); 125 sparse from 601 |
| R09 | L72 | 450 per stream needs about 4,000 streams; caches at 1,000 tokens about 1.3 TB; spare 36 GB | MATCH | 1.786e6 / 450 = 3,968; 4,000 x 0.32768 GB = 1.31 TB; 4 x 44 - 140 = 36 GB |
| R10 | L72 | Spare holds about 110 users at 1,000 tokens, 27 at 4,000, one at 100,000 | MATCH | 109.9; 27.5 (27); 1.10 (one) |
| R11 | L72 | 110 users at 450 is under 3 per cent of dense peak | MATCH | 49,500 / 1.786e6 = 2.77 per cent (1.39 per cent of sparse) |
| R12 | L72 | Revised open-question wording; "bandwidth slope" omission | MATCH | Wording agrees with 6Z-22; the conclusion (utilisation far below peak, or 450 not per user, remain; T0 open) follows from the figures |
| R13 | L7, L68, Table 6.4 | "The Cerebras source ... gives no number" (quote of "enables many concurrent users" removed in L68) | MATCH | 605 as in round-5 A07; the quotation is still carried in Table 6.4 |
| R14 | L276 | "304 to 607" first-generation Groq chips | MATCH | 220 MiB = 230.7 MB; 70 GB / 230.7 MB = 303.5 (304); 140 GB gives 606.9 (607) |
| R15 | Proposition 3 | MLPerf, press-test, Table 6.3 sentences edited for punctuation only | MATCH | No number or source changed |
| R16 | L133 | "a mixture-of-experts model ... quantised to 4.25 bits so that it fits one 80 GB GPU"; "at 4.25 bits it would need about 62 GB" | MISMATCH | 645 live: "quantization of the MoE weights to MXFP4 format, where weights are quantized to 4.25 bits per parameter. The MoE weights are responsible for 90+% of the total parameter count, and quantizing these ... enables the larger model to fit on a single 80GB GPU"; checkpoint size 60.8 GiB (65.3 GB). Round 5 text said "whose expert weights OpenAI quantises"; the round-5 revision dropped that clause, so the sentence now says the whole model is at 4.25 bits. The 62 GB (116.83e9 x 4.25 / 8 = 62.07 GB) is the book's arithmetic and is stated as "would need", so it is acceptable beside the 65.3 GB checkpoint if the first sentence is restored |
| R17 | other edits | Reworded: Graphcore "became a SoftBank subsidiary with up to GBP 1 billion announced for a Bengaluru campus"; "Edinburgh, in the United Kingdom"; "procures"; "queuing" | MATCH | Meaning unchanged; 639, 696 as previously read |

## Part C. Sources and citations
- 132 citations in the body, number and anchor agree in all 132. 74 distinct numbers cited, 74 listed under Sources (numbered 1 to 74, no gaps); the sets of (number, label) pairs are identical both ways; one label per number.
- Labels equal author and year of `bibliography_06.md` (undated entries 601, 602, 651, 664, 665, 667, 677, 678 carry "n.d."; the script found no author or year difference), source 716 "NVIDIA, 2026" and source 2 "Nordqvist, 2026". No citation added or removed since round 5.
- Not run: `bookengine` is not on the path in this session (command not found), so the engine tests were not repeated; the round-5 and editor runs reported 0 problems. Anchor resolution in the integrated tree not checked.

## Counts
17 rows. MATCH 16, MISMATCH 1 (R16), UNVERIFIABLE 0. Part C: 0 mismatches.

## Verdict
NOT ZERO MISMATCHES. One mismatch:

1. R16 (L133): "quantised to 4.25 bits so that it fits one 80 GB GPU" attributes 4.25 bits to the whole model. 645 says the MoE weights (over 90 per cent of parameters) are quantised to 4.25 bits (MXFP4); the checkpoint is 60.8 GiB. Restore "whose expert weights OpenAI quantises to 4.25 bits" (or "with its mixture-of-experts weights quantised to 4.25 bits"), and keep "at 4.25 bits it would need about 62 GB" as the book's arithmetic, preferably with "all parameters" stated.

Confirmed: USD 0.76 and USD 0.0727; 3.3 and 3.7; the 6Z-22 arithmetic; the Norway/Finland and Helsinki quotations; the Sources list both ways.
