# Critic, Chapter 7, round 3

Chapter: `docs/07_cpus_npus_and_the_edge.md` (prose 6,452 words by my count: excludes tables, code, citations and Sources; includes headings and captions). Date of review: 2026-12-04. Checked against `research/QUALITY_RUBRIC.md` (30 items), WRITING_PLAN 0.1, 1, 1.1 and brief 2.1 (Chapter 7), `docs/CHAPTER_AUTHORING_GUIDE.md`, `docs/EXAMPLE_ORGANISATIONS.md`. Read first: `critic_07_round1.md`, `critic_07_round2.md`, `factcheck_07_round2.md`, `revision_07_round2.md`. Each round-2 objection was re-tested against the text, not the revision log.

Independent checks this round: AI Act consolidated text of 2026-07-27 (`data/law/02024R1689-20260727.eng.xhtml`) compared with the original (`32024R1689.eng.xhtml`) for Articles 2(2), 6, 25(3), 113 and Annexes I and III; Regulation (EU) 2026/1744 Article 3; Machinery Regulation Article 25, Annex III 1.2.1 and Article 54; CRA Articles 2 and 71; MDR Annex VIII Rule 11 and Article 52(7); the ledger (`claims_07.md`, rows 7R-01 to 7R-23, 7E-02, 7E-04, 7A-12); `open_issues_07.md`; Figure 7.1 source; the YAML block parses (43 lines). The MLPerf `summary.csv` is not in the repository and was not re-fetched; every Table 7.1 value was checked against ledger 7R-11 and 7R-14 and every derived number recomputed from the table. `bookengine` is not installed here, so `bookengine test -q` was not run. All 75 cited numbers exist in `research/bibliography_07.md` and in the chapter's Sources list; none is uncited.

## A. Status of the 28 round-2 objections (tested against the text)

| R2 | Status | Note |
|---|---|---|
| 1 headline range, "smallest node" | Mostly | Server and Offline are separate, "smallest" is gone, percentages are stated as Intel's row. The replacement "The slowest GPU rows in the file" is unqualified, and the fact-check's wording "among the rows read" was not applied (objection 7 below). |
| 2 W5 and edge rows | Resolved | W5 sentence in the Answer; Thor, GB10 and RTX PRO rows used with grades; the Thor row set against the 13.5 GB and 49.5 ms arithmetic and called "consistent, not a test"; embedding in Scope. |
| 3 comparator precision and availability | Resolved | Availability, Precision and Grade columns; H200 marked rdi and individual; accuracy gate given; no CPU-only Interactive row stated. |
| 4 AI Act route | Partly | Table row, Proposition 7, vehicles, Article 25(3) fixed. Article 2(2) is quoted from the original Act, not the consolidated text the chapter says it read (objection 1). |
| 5 E1 for vendor rows | Resolved | Grade rule: vendor's own submission E4. Residual: OEM rows are E1 although the chapter itself says they show reproducibility on Intel's software (objection 8, cosmetic; decision recorded for Chapter 2). |
| 6 "through batching" | Resolved | Now a lower bound on requests per pass; memory configuration "not in the file"; both ceilings given (211 and 154). |
| 7 quarter-of-bound figure | Resolved | Both bit widths and the 135 GB/s assumption stated; the Answer carries only the 0.6 to 1.2 per cent bound. |
| 8 NPU verdict LLM-only | Resolved | "For LLM prefill and decode" in the section, Proposition 3 and the Summary; no perception-on-NPU measurement said to be opened. |
| 9 "no E1 NPU ranking" | Resolved | "Whether an audited NPU ranking exists elsewhere is not established"; Mode 2 "split". |
| 10 MDR Rule 11 | Resolved | Rule 11 and Article 52(6), (7), Annex IX 2.1 stated; I checked Rule 11 and Article 52(7) against the cached MDR text. |
| 11 Article 26 tense | Resolved | "apply from the dates in Table 7.2 (*expected*)"; road machine conditional. |
| 12 "edge" definition | Resolved | Two cases; near-data server counted with the pooled side; MLPerf "edge" and Tiny named; "wall" and "meter" separated. |
| 13 placement record | Resolved | Six rules map to Figure 7.1; KV cache in R1; Table 7.4 now totals. See objection 6 for the figure itself. |
| 14 Summary claims | Partly | Buyer requests moved into the body; "an audited round" singular. Two Summary sentences still outrun the body (objections 3, 4). |
| 15 labels | Resolved | Support-period sentence is *expected* with an *observable* basis; the throttling sentence replaced by "no sustained-throughput measurement was opened". |
| 16 latency conclusion | Resolved | Marked as the book's reading, restated as a bound on impossibility; Corneo's medians stated as not opened. |
| 17 trajectory, supply | Resolved | Apple's 64.4 qualified (full optimisation package) with the pro-edge reading; data-share forecasts disposed of as a class. |
| 18 repetition, length | Mostly | 6,452 words, inside the plan's 7,000 ceiling, above the Guide's 5,500 (the plan is the brief). Residue in objection 14. |
| 19 C2C scope | Resolved | The 900 GB/s is stated as Grace Hopper, one GPU per link; no mixed ratio remains. |
| 20 to 28 | Resolved or cosmetic | 114 streams correct; Proposition 5 reworded; CRA Article 2 exclusions cited; "determines"; Table order 7.1 to 7.4 follows first mention; Hansa conditional. Orin and Hailo-10H years remain "not established" (objection 11). |

The revision log is again not fully reliable: it says the fact-check's A4 wording ("among the rows read") was applied (it was not), and it says the critic's Article 2(2) wording "does not match the consolidated text" (it matches; the chapter's does not).

## B. Objections, ranked by severity

### Substantive

**1. Items 18, 12, 8. SUBSTANTIVE. Article 2(2) of the AI Act is quoted from the pre-Omnibus text and presented as the consolidated one.**
Location: "Vehicles and machinery take a different route" paragraph; Table 7.2 AI Act row ("Section B products (vehicles, machinery) only Article 6(1), 102 to 109, 112"); ledger 7R-20; `open_issues_07.md` line 28.
Problem: the chapter says the Act is read "as of 4 December 2026" in the consolidated version and that Annex I Section B includes the Machinery Regulation "in the consolidated text read", which is the 2026-07-27 text. In that same text Article 2(2) reads: "only Article 6(1), Article 60a and Articles 102 to 112 shall apply. Articles 57, 58 and 59 shall apply only in so far as the requirements ... have been integrated in that Union harmonisation legislation." The chapter gives "Article 6(1), Articles 102 to 109 and Article 112 ... and Article 57", which is the original 2024 wording (checked in `32024R1689.eng.xhtml`). The two halves of the paragraph therefore come from two versions of the Act. The round-2 critic had the consolidated wording right; the revision rejected it without reopening the consolidated file. The same wrong quotation sits in ledger 7R-20, which labels it "consolidated 2026-07-27". Article 60a (real-world testing for Section B products) is new and relevant to a vehicle or machine maker.
Resolve: restate Article 2(2) as in the consolidated text (Article 6(1), Article 60a, Articles 102 to 112; Articles 57, 58 and 59 conditional), in the paragraph and Table 7.2; correct ledger 7R-20 and the open-issues line; add Article 60a in one clause.

**2. Item 1. SUBSTANTIVE. The Answer in brief does not answer the energy limb of the research question and does not match the Summary.**
Location: research-question box ("on measured throughput, memory fit, energy and the legal route"); Answer in brief; Summary paragraph 3.
Problem: the question promises what the evidence supports on energy. The Answer mentions energy only as "no power data" for edge rows. The chapter's energy findings (one edge-against-server measurement favouring a batched server about three times; a laptop NPU at about a quarter of the CPU's energy per RAG query in one study; phone NPU energy dependent on framework, 0.087 to 0.32 J per token) appear in the body and Summary but not in the Answer. The rubric requires the Answer to match the Summary.
Resolve: add one clause to the Answer: for energy, no wall-power figure per token exists for this hardware, one phone-against-server study favours a batched server about three times, and NPU energy results depend on the framework.

**3. Items 21, 14, 8. SUBSTANTIVE. The Summary's T2 sentence claims more than the two preprints show.**
Location: Summary paragraph 2, "an under-sized host can raise time to first token in two preprints"; Proposition 1.
Problem: only Chung et al. measure time to first token against CPU allocation. Meng et al. (ledger 7A-12) show that CPU-memory KV-cache offload is limited by PCIe bandwidth, with GPUs at 28 per cent of rated TDP; that is a transfer-path result, not host under-sizing and not time to first token. The body describes the two correctly; the Summary merges them. "The host CPU is a term in the token ledger" is also asserted with no host-CPU joules or tokens figure in either paper.
Resolve: "in one preprint an under-sized host raised time to first token by 1.47 to 7.11 times, and in a second PCIe limited KV-cache offload"; say Proposition 1 is a hypothesis for the ledger, not a measured term.

**4. Items 21, 2. SUBSTANTIVE. The Summary's T1 verdict ("the result is partial") is not derived.**
Location: Summary paragraph 2.
Problem: T1 is about fit against rank on cost and energy per token at stated latency; its disconfirming observation is one architecture matching the best on cost and energy across W1 to W4. The chapter has no cost or energy per token for any CPU row, no CPU row in the Interactive scenario (an absence, not a failure), and says so. The only evidence is that a CPU node meets a loose latency tier at a small share of GPU throughput. That neither supports nor weakens T1 as stated; "partial" does not say which part, and the rubric asks for supported, weakened or open with the reason.
Resolve: "On T1 the evidence is open: a CPU node met a loose latency tier, and no cost or energy per token exists to compare it with a GPU", or name what "partial" supports.

**5. Items 8, 3, 4. SUBSTANTIVE. Uncited claims remain in the counter-position and the modes table, and one concession contradicts the only study opened on it.**
Location: counter-position, third paragraph ("the vendors' own designs are hybrids, as Private Cloud Compute and Google's routing show"; "For a phone already owned, embodied carbon is sunk"); fifth leg ("a request costs a charged battery, and some uses have no network"); Mode 0 row.
Problem: (a) "Google's routing" has no citation; the routing paper (Hybrid LLM, source 784) was dropped as uncited and is by Microsoft authors, not Google's. (b) The Mode 0 claim that Gemini Nano, Apple's model and Phi Silica "are designed by their vendors for offline and privacy-sensitive tasks" rests on the Android documentation (ledger 7E-33), dropped from the bibliography as uncited; Microsoft's Phi Silica note (776) says it was designed for Copilot+ PCs, not for offline use. (c) The energy leg of the edge case has no evidence at all, so it is not stated at its best (item 3). (d) "Embodied carbon is sunk" is the book's concession, unsourced; the one life-cycle study opened (Guégain and Coignion, ledger 7E-04) reports 84 to 90 per cent of the phone's local impact as embodied carbon and 5 to 7 times more CO2e per token than a batched server. The chapter reports neither, and its concession is stated as if it removed the study's point.
Resolve: cite or cut "Google's routing" and the Mode 0 claim (reinstate source 787 if used); give the energy leg a source or say it is asserted without evidence here; report the life-cycle result in one sentence and state the "sunk" concession as the book's allocation choice, with the study's contrary accounting.

**6. Items 2, 3, 17. SUBSTANTIVE. Figure 7.1 contradicts the chapter's own reading of residency and drops a duty-bound load that does not fit.**
Location: Figure 7.1 (nodes B, D, E), caption; counter-position answer on GDPR Articles 44 and 28(3)(a); YAML R3.
Problem: the figure sends "Residency or offline duty? Yes" to "Edge, accept fleet security duty". The text says residency is "a transfer and contract question, not a prohibition" and counts a regional platform as a near-data server, which can satisfy residency without a device. Offline duty and residency are different tests with different outcomes. Also, a load that fails the first test (does not fit) goes to "Data centre or cascade" before the duty test is reached, so a load that may not leave the site and does not fit has no path; the chapter's own concession ("where the data class or the network fixes the location, the edge fits whatever the energy ratio") is not drawn.
Resolve: split D into "no network, or data may not leave the site" (edge or on-site server) and "residency only" (near-data server in the jurisdiction); add an exit for a duty-bound load that does not fit; adjust R3 to match.

**7. Items 7, 12. SUBSTANTIVE. "The slowest GPU rows in the file" is an unqualified superlative and the fact-check mismatch A4 is not resolved as recorded.**
Location: "Reading the comparison" paragraph.
Problem: the ledger (7R-11) lists three four-B70 rows (Intel, Supermicro, QCT) and no scan of all GPU rows for this model; QCT's Server value (4,122.73) is below the Intel row used in the table (4,173.25). The fact-check asked for "among the rows read"; the revision log says it did so; the text says "in the file". The 27 and 42 per cent are Intel's row, not the slowest GPU row.
Resolve: "the slowest GPU rows among those read"; or scan the file and record the result in a ledger row; say 27 and 42 are against Intel's row.

### Cosmetic

**8. Items 9, 25. COSMETIC. OEM rows are graded E1 beside a sentence that says they show reproducibility on Intel's software.**
Location: Table 7.1 Grade column; Grade rule paragraph. The rule is consistent with WRITING_PLAN 0.1 (audited MLPerf is the named E1 example), so the grade stands, but the Dell, Cisco and Supermicro rows rest on Intel software. The decision awaits Chapter 2, which is a stub, and is recorded in `open_issues_07.md`. Resolve: add "on the vendor's software" to the Grade column header or note.

**9. Item 18. COSMETIC. Article 6(1a) to (1c) of the consolidated Act are not mentioned.**
Location: AI Act paragraph. Article 6(1a) excludes AI systems used solely for non-safety aspects (user assistance, performance optimisation, service efficiency, automation, convenience or quality control) from "safety component"; 6(1b) restores those whose failure endangers health and safety. This bears on perception hardware in machines. Resolve: one clause.

**10. Items 11, 10. COSMETIC. No as-of date for the MLPerf round, and rules read from the master branch.**
Location: Table 7.1 caption; "The audited result is a batched one". Give the v6.1 publication date; say the rules page was read from master because the v6.1 tag could not be opened (fact-check A8).

**11. Items 25, 27. COSMETIC. Blank years in Table 7.3.**
Orin and Hailo-10H "not established"; Grace availability "not verified"; DRIVE Thor "target Q4 2025" is a past target; the column is year of availability.

**12. Items 8, 7. COSMETIC. Small uncited or unqualified phrases.**
"laptops of 16 GB, which is why such models ship" (no source, causal claim); "the largest module" (largest of those listed); "Mobileye" named with no source (774 was dropped).

**13. Item 18. COSMETIC. Machinery row cites no article for the delegated acts.**
"AI delegated acts expected by 2 Aug 2028" rests on Article 8, third paragraph, of Regulation 2023/1230 as inserted by Regulation 2026/1744 Article 3(1) (checked); add it to the row.

**14. Items 6, 14. COSMETIC. Residual repetition.**
"Reading the comparison" restates the Answer and Table 7.1 percentages; the CRA reporting, application and standards sentence still restates Chapter 22.

**15. Item 27 and the reader's brief. COSMETIC. No single reader action and nothing for employee representatives.**
The buyer questions, the Nordvik measurement and the YAML hold the actions but the chapter ends on what would settle the edge claim, not what a reader does. On-device AI on staff data (GDPR Article 32 fleet duty, deployer duties for workplace systems) is not framed for employee representatives. Resolve: one closing sentence listing three actions; one clause on staff data.

**16. Items 25, 9. COSMETIC. "Server-class GPU throughputs" includes a desktop GB10; Atlas rows have no grade.**
The Dell Pro Max GB10 is a desktop system; the DGX Spark and Strix Halo agentic rows (one software company) are not graded.

**17. Item 28. COSMETIC. Length.**
6,452 words against the Guide's 5,500; inside the plan's 4,500 to 7,000.

**18. Items 12, 15. COSMETIC. Process records.**
The revision log misreports A4 and the Article 2(2) check; correct them when objections 1 and 7 are fixed.

## C. Recomputation of every derived number (done by me)

| Statement | Inputs | Result | Agrees |
|---|---|---|---|
| Socket peak, two sockets | 12 x 8,800 x 8; x 2 | 844.8 GB/s; 1,689.6 GB/s | yes |
| DDR5-6400 socket, node | 12 x 6,400 x 8; x 2 | 614.4; 1,228.8 GB/s | yes |
| Batch-1 ceilings | 1,689.6 / 8; 1,228.8 / 8 | 211.2; 153.6 tokens/s | yes (211, 154) |
| Multiples | 1,139.51 and 1,916.74 over 211.2 and 153.6 | 5.40, 9.08; 7.42, 12.48 | yes |
| Table 7.1 Server percentages | 1,139.51 over 1,101.19; 516.01; 1,030.45; 4,173.25; 7,376.60; 20,420; 156,867; 151,116 | 103.5; 220.8; 110.6; 27.3; 15.4; 5.58; 0.73; 0.75 | yes |
| Table 7.1 Offline percentages | 1,916.74 over 1,833.97; 1,227.99; 2,068.63; 4,613.28; 7,796.59; 21,266; 161,767; 159,278 | 104.5; 156.1; 92.7; 41.5; 24.6; 9.01; 1.18; 1.20 | yes (104.5 shown as 105) |
| Cisco against Dell Offline | 2,068.63 / 1,227.99 | 1.68 | yes (1.7) |
| Supermicro against Intel | 1,101.19 / 1,139.51; 1,833.97 / 1,916.74 | 96.6; 95.7 per cent | yes ("within about 4") |
| Streams at TPOT 100 ms | 1,139.51 / 10 | 113.95 | yes (about 114) |
| 4, 8 and 70 GB weights at 4 bits | 8, 70, 405 x 0.5 | 4; 35; 202.5 GB | yes |
| T5000 ceiling | 273 / 4 | 68.25 | yes |
| Operations per byte | 45e12 / 135e9 | 333 | yes |
| Decode bound on peak | 4 / 333; 2 / 333 | 1.20; 0.60 per cent | yes |
| Measured operations | 14.19 x 2 x 4e9 / 45e12 | 0.252 per cent | yes |
| Share of bound | 0.252 / 1.07 (4.5 bits); 0.252 / 0.60 | 24; 42 per cent | yes ("a quarter", "two fifths") |
| 4.5 bits and 8 bits | 4e9 x 4.5 / 8; 4e9 | 2.25 GB; 4.0 GB | yes |
| Ceilings and shares | 135 / 2.25; 14.19 / 60; 8.17 / 60; 135 / 4.0; 14.19 / 33.75; 8.17 / 33.75 | 60; 23.7, 13.6; 33.75; 42.0, 24.2 per cent | yes |
| Thor | 27e9 x 0.5; 13.5 / 273; 1,466 / 49.5 | 13.5 GB; 49.5 ms; 29.6 passes | yes |
| Grace to Vera, LPDDR5X to HBM | 1.2 / 0.512; 16,000 / 512 | 2.34; 31.25 | yes (about 2.3; 1/31) |
| Fibre | 299,792.458 / 1.4682 | 204.19 km/ms; round trips 0.98, 4.90, 9.79 ms; 7 ms is 714.7 km one way | yes |
| Image | 53.5 x 8; 8.4 x 8 | 428 Mbit; 67.2 Mbit | yes |
| Table 7.4 | 428 Mbit at 100, 1,000, 10,000 Mbit/s plus 0.49 and 4.90 ms | 4,280.5 / 4,284.9; 428.5 / 432.9; 43.3 / 47.7 ms; ratios 873, 87.3, 8.7 | yes |
| YAML | 2.0 + 1.0 against 16 x 0.5; 0.0672 s; 0.428 + 0.0049 | 3.0 <= 8.0; 0.067; 0.433 | yes |
| Intel NPU rise | 50 / 11 | 4.5 | yes (not stated in text) |

Nordvik and Hansa facts agree with `docs/EXAMPLE_ORGANISATIONS.md`; the identifiers follow the NN-SS format. Every derived number agrees; no arithmetic objection stands.

## Counts

Total 18: 7 SUBSTANTIVE (objections 1 to 7) and 11 COSMETIC (objections 8 to 18). Round-2 status: 19 resolved, 7 mostly or partly resolved (R2 1, 4, 14, 18 and cosmetic residue), none unresolved.

Top three: 1 (Article 2(2) is the original text presented as the consolidated one, in the chapter, Table 7.2 and the ledger), 5 (uncited counter-position and Mode 0 claims, and an embodied-carbon concession that the one study opened contradicts), 6 (Figure 7.1 sends residency to the device against the chapter's own GDPR reading).

## Verdict

**CANNOT CLOSE.** Seven substantive objections remain. Objection 1 is a legal statement contradicted by the instrument the chapter says it read (rubric 18) and is also a ledger error (rubric 12); objections 3 and 4 are Summary claims the body does not carry (rubric 21); objection 5 leaves uncited factual claims and a one-sided concession in the counter-position (rubrics 3, 8); objection 6 is a decision rule that contradicts the text; objections 2 and 7 are one-clause fixes. All are small in text and none needs new research beyond reopening the consolidated AI Act, which is already in `data/law/`. The arithmetic, the Table 7.1 values against the ledger, the bibliography, the YAML and the structure pass. A round 4 with these seven fixed should close the chapter.
