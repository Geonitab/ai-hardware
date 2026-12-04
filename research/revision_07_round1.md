# Revision, Chapter 7, round 1

Date: 2026-12-04. Chapter: `docs/07_cpus_npus_and_the_edge.md`. Prose about 6,995 words by the counting method of `wc.py` (excludes tables, code, citations, Sources; includes captions and the research-question box); the first draft counted 6,855 by the same method. The chapter was rewritten where objections were substantive and cut elsewhere (law mechanics, KV offload, roofline derivation, batching, vendor lists, Phi-3, PowerInfer-2, Google fleet energy, CEN-CENELEC). Sources dropped as uncited: 721, 730, 772, 782, 785, 799. Sources added: 778 (MLPerf Client benchmark page, opened this session), 779 (MLPerf Inference rules page, opened this session, read through a summarising tool).

New checks done this round (read in this session): MLPerf Inference v6.1 `summary.csv` parsed (492 rows; Llama 3.1 8B closed datacenter rows, CPU-only hosts, edge rows, `has_power` field); rules page for Llama 3.1 8B; arXiv pages 2609.11940 and 2601.19910; mlcommons.org/benchmarks/client/; `fetch_eu_law` for AI Act Articles 3, 6, 26, CRA Article 12, Machinery Articles 3 and 54.

## Critic objections (32)

| # | Resolution |
|---|---|
| 1 | Question reworded to feasibility, measured throughput, memory fit, energy and legal route; the box and the Answer in brief say that no cost per token or wall-power joules per token exists in the evidence; Summary repeats it. |
| 2 | Proposition 2 restated (audited round, stated latency constraint, 8B INT8, by batching, nothing for retrieval, larger models or cost). "Viable" and "and for no more" removed; concurrency defined (about 110 streams at the 100 ms TPOT bound, E5); retrieval paragraph says no CPU retrieval result at a stated scale exists in the sources. |
| 3 | Rewritten. The 5.7 times ratio is a batch-1 ceiling (211 tokens/s for 8 GB on 1.69 TB/s); measured 1,139.51 and 1,916.74 are 5.4 and 9.1 times that, needing 9.1 and 15.3 TB/s if streamed once per token; so batching; "first-order reason" dropped for batched regime. Assumed AMX peak (524 TOPS, labelled assumption) added. Ledger 7R-01 to 7R-04, appendix script. |
| 4 | Grade rule paragraph (E1 as audited round, submitter the vendor, no conclusion on that row alone, replication by Supermicro within about 4 per cent, all on Intel software). Other CPU-only rows added (nine for this model, 33 overall, all Intel Xeon 6) and non-linear scaling; Table 7.1. |
| 5 | "Four-GPU node" and "workstation-class" removed from headline sentences; whole range given (H200 15 and 25 per cent, B300 5.6 and 9.0, eight-GPU about 1, B70 27 and 42 as the smallest node). Context length, output length and the Server TTFT 2,000 ms and TPOT 100 ms stated (rules page, source 779); software-sensitivity noted by the v6.0 to v6.1 paragraph. |
| 6 | Reworded to an upper bound at batch 1; measured about 0.3 per cent (26 per cent of the bound); 0.6 per cent at 8-bit weights; Answer in brief, Summary and Proposition 3 now say "at most" and "measured used about a quarter of that bound". |
| 7 | Cai's prefill finding reported; the two phone studies stated to disagree; Li's range scoped to per-invocation matrix multiplication; software offered as the candidate explanation and labelled the book's reading; energy result flagged framework-confounded in text; Proposition 3 and Summary weakened ("open"). |
| 8 | Opening names T1 and T2 as tested, T0 illustrated, T3 not tested; Summary restated (T2 for host CPU and TOPS, T1 partial, T0 an illustration). The "five years outlasts" sentence replaced by an observable (Intel NPU 11 to 50 TOPS) in the buyer paragraph. |
| 9 | Counter-position restated in five legs (privacy and sovereignty, cost, supply, trajectory, energy and offline), each answered; strongest cost form stated and marked untestable; Apple quality drop used against the trajectory leg; "edge" defined with three sub-cases in the scope paragraph; model quality added to Figure 7.1 and the concessions. |
| 10 | Proposition 5 renamed and hedged ("in one preprint", "a phone cannot pool users"); report separated from the book's reading; contrast framed as pooling (a location effect of a kind); "best case" batch noted; hedge repeated in the modes table. Section renamed "Pooling, latency and payload". |
| 11 | "The only audited energy per inference" removed; text says MLPerf Tiny is the one with energy results among benchmarks opened; MLPerf Inference edge rows read from the v6.1 file (24 rows, five organisations, `has_power` false for all); power pages and earlier rounds stated as not opened. |
| 12 | Scope paragraph added after the research-question box (cost, MCUs, control-loop deadlines, mobile GPUs, European-strength claim). |
| 13 | Proposition 4 restricted to memory fit and peak bases; live case stated (4-bit 8B fits phones and laptops); closing sentence says the chapter does not show that power or safety binds. Section renamed. |
| 14 | Omnibus timeline to a pointer (Chapter 22) with two sentences; batching and energy per token to a pointer (Chapter 14); memory tiers to Chapter 9; roofline to Chapter 2. About 1,350 words removed in total across the chapter relative to the expanded draft. |
| 15 | Nordvik example: assumptions marked; sensitivity Table 7.4 (100 Mbit/s to 10 Gbit/s, 50 and 500 km: about 8,700 to 9); realistic cells named; 1 Gbit/s gives about 87; R2 and the outcome both `undecided`; the sentence "the evidence supports" removed. YAML and appendix script updated. |
| 16 | Provider and deployer used (Articles 3(3), 3(4), 26); written from the manufacturer's side with a closing buyer paragraph (questions to ask); Nordvik's road-maintenance machine (March 2027) used; MDR class rules stated as not read (Table 7.3 caption now "texts read", not "verified"); RED exemption (2022/30 Article 2) added; 6(1b), Machinery Article 3(3) "independently placed on the market", CRA Article 12(1)(c) added. |
| 17 | GDPR Article 25 reading marked as the book's with the Article's conditions quoted at the same point; Table 7.3 row says "the book reads into Article 25". |
| 18 | Dates labelled *expected* with the instrument as basis (Article 113(c), Machinery Article 54, CRA Article 71(2)); delegated acts separated; Qualcomm expectation attributed (kept as a vendor position, not as a forecast of the book); cadence sentence replaced by the observable. |
| 19 | "Idle" removed; "under-utilised" with the 28 per cent and 1.47 to 7.11 figures; "continuous load" deleted. |
| 20 | Modes 3 and 5 now say "No evidence in this chapter". |
| 21 | "No named forecast was found", with the scope searched (vendor, analyst, IEA and operator material available to the chapter) and what a forecast would have to define; Proposition 6 and Summary carry "found". |
| 22 | arXiv pages re-opened: 2609.11940 is listed with a single version submitted 10 July 2026; 2601.19910 submitted 16 December 2025, as the arXiv pages state, although the identifiers sit outside the usual month blocks; chapter follows the arXiv listing (recorded in ledger 7R-10; the oddity is arXiv's, not a transcription error). Machinery Article 54 re-read: "It shall apply from 14 January 2027" (the 20 January recollection is not the text). |
| 23 | First-person research-log phrases removed or recast ("was not checked", "none found"). |
| 24 | "won", "lost" and "the edge wins" replaced by "slower", "lower energy per token". |
| 25 | "The one energy measurement" replaced by "the one edge-against-server energy measurement" (in the counter-position as "the one measurement" with its scope); comparability sentence reworded to "across precision and sparsity"; sustained against peak sentence added in the TOPS paragraph. |
| 26 | Years left as "not stated on the page cited" for Orin and Hailo-10H; one preprint grading rule added in the dated-record introduction (E2 for preprints until peer reviewed; E1 for audited rounds); Guégain, Li, Cai, Cheng and Lai, Chung, Meng all E2. |
| 27 | Tables under "The dated record"; worked example, usage modes and Nordvik under a new "## Placement in practice"; Summary ends with the three measurements to ask a supplier; buyer questions in the legal section. |
| 28 | Answer in brief kept as a single italic paragraph of three sentences; opening shortened. |
| 29 | Figure 7.1 re-drawn (quality test, cascade merged into the "no or partly" branch to keep 12 boxes or fewer, 1,702 px wide), caption says it is the author's rule. |
| 30 | Forecasts dated in the text (22 June 2026, 28 August 2025, February 2024); "later revisions seen and not opened" added. |
| 31 | "About 870" kept only for the cell it belongs to (100 Mbit/s, 500 km); Table 7.4 and YAML give 87 at 1 Gbit/s. |
| 32 | Hansa sentence reworded (sizing of the host CPU is the lever); "built for vision models" deleted (not in the datasheet quotes); caption "verified" replaced. "the Article does not name them" sentence order kept inside a parenthesis. |

## Fact-check rows (136)

| Rows | Result | Resolution |
|---|---|---|
| 12, 122 (Vera) | MISMATCH | Text and Table 7.2 now say the update of 27 August 2026 says Vera "begins shipping at scale" and that AWS had received its first server; May deliveries without a day. |
| 19, 21, 135, 136 (MLPerf comparison) | MISMATCH | The false "no NVIDIA or AMD GPU row" sentence deleted; whole range given including H200 (15, 25 per cent) and B300 (5.6, 9.0); Answer in brief and Summary name the comparators. |
| 22 | NO LEDGER ROW | "Workstation-class" deleted everywhere; the B70 is "the smallest GPU node in the file". |
| 33, 125 (Qualcomm 723) | MISMATCH | Relabelled "Snapdragon X brief, 8-core X1-26-100 and X1-26-101"; Table 7.2 row renamed; worked example says the X1E80100 bandwidth was not read and is assumed. |
| 37 | NO LEDGER ROW | Ledger rows 7R-01 to 7R-09 added for the derived figures (1.2, 1.1, 0.6, 0.3 per cent). |
| 45 | UNVERIFIABLE | Source 778 added (benchmark page opened); 731 and 732 cited for NPU paths only. |
| 47 | UNVERIFIABLE | Negative claim hedged ("in the pages that could be read"). |
| 61 | UNVERIFIABLE | Stated as "not verified". |
| 62 | MISMATCH | Quoted with the verb "targets"; both statements called targets, not ratings. |
| 73 | (match, grading advice) | "Gap tracks batching" labelled the book's reading; graded E2. |
| 90 | UNVERIFIABLE | Hedged ("none found" with scope). |
| 124 | MISMATCH | Renamed "6th Gen EPYC (Zen 6), 9996"; "9006" and "Venice" removed. |
| 133 | NO LEDGER ROW | Mode 3 claim replaced by "No evidence in this chapter". |
| 39, 41, 94, 100, 107, 112, 118, 59, 53, 63, 64, 67, 71, 74, 131 (optional corrections) | MATCH with optional fix | Applied where cheap: Li scope, per-query energy, 6(1b), "independently placed on the market", Article 12(c), RED exemption, 25(2) in Table 7.3, sparsity not stated for DRIVE Thor, Apple "after its optimisations", X5 series, "described as single-stream", Cosmo named, iPhone external meter. Not applied: separating the one-year and five-year scopes was applied; naming the MLPerf Tiny submitter, "17 of 18 on the iPhone" and the Jetson DRIVE "per SoC" caveat were left out for length. |
| 108 | (match) | "ENISA" attribution left as the Commission's statement. |
| All other rows | MATCH | No change except where sentences were shortened; every figure kept is unchanged. Rows whose sentences were deleted for length (Phi-3, PowerInfer-2, Google fleet energy, EN 40000, Intel 185H prose citation moved to the buyer paragraph) no longer appear in the chapter. |

## Items still open

- v6.0 values in Intel's statement (repository unreachable): stated as unchecked.
- Whether MLPerf counts output tokens only for the 8B benchmark: not checked; the batch argument does not depend on it beyond the factor stated.
- MDR Annex VIII classification rules: not read (stated in the chapter).
- Whether any CRA standard is cited in the Official Journal; Official Journal changes to EN 18031: not queried.
- Editorial: the Machinery date wording is labelled *expected* on the instrument; Chapter 22 owns the timeline.
- Word count sits near the ceiling by the stricter counting method; any addition in round 2 must be paid for by a cut.
