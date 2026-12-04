# IT-architecture validation, Chapter 3 (round 2)

Scope: `docs/03_from_cpu_to_accelerator.md` (447 lines, read in full), prior `research/_work/itarch_03_r1.md`, `research/claims_03.md`, `research/bibliography_02.md`, `research/bibliography_03.md`, `docs/EXAMPLE_ORGANISATIONS.md`, `docs/images/diagram_03_from_cpu_to_accelerator.mmd` and the `.png` (not re-rendered; `bookengine` is not installed here). The chapter was not edited. Blocks were extracted to `/tmp/claude-0/s/258790160884/scratchpad/ch3r2/` and run with `python3 -I`.

## Verdict

All round-1 structural defects are fixed (duplicated table, FY2026 split removed from the table and text, GPT-3 (s)/(b) marks, grade counts, 9 November ordering, "rounded" wording, YAML fields). Remaining: one open input (Q3 FY2027 107.6 billion is Data Center or total revenue), three ordering or keying defects in the status register (Blackwell shipping row, Ironwood row, TPU v3 row), grade inconsistencies in the register (E3 vs E4 for the same kind of vendor status statement), one weak sentence on ridge points, a diagram that draws a hand-over where the chapter argues coexistence, and minor gaps in the YAML record. No arithmetic error in the chapter. No em-dashes. No attack tooling.

## 1. Code blocks

| # | Lang | Lines | Result |
|---|---|---|---|
| 1 | python (l. 188-228) | 39 (under 60) | Runs under `python3 -I`; output equals the results table row for row |
| 2 | yaml (l. 258-284) | 25 (under 60) | `yaml.safe_load` parses; dates load as dates; strings with colons are quoted |

No JSON block. Script output: implied doubling 1.7, 3.3, 6.1, 23.4 years; 59 percent and 3.5 percent; Epoch 5.9 and 5.2 months; Ho 2.83, 5.28, 1.81; ridge 2706, 139, 201; 1353 with MAC as one; 2.50 and 1.73; 13652, 31.8, 1.7 and 20.0; Compute x2.6, Networking x1.5; revenue factors [3.2, 2.4, 1.7], 12.9. Every printed value agrees with the table (l. 230-237). The sentence at l. 186 ("other ratios ... are single divisions of the printed figures") now covers the figures not in the script (1.4, 2.3, capex, 44 and 73 percent); acceptable.

### YAML claim-dating record against the practical guide (l. 247-256, 286)

| Step or done-criterion | Finding |
|---|---|
| 1 Name the object | MATCH: vendor, generation, product, scope, precision all present |
| 2 Primary document, type, date, grade; "no E1 exists, say so" | PARTIAL. `source` holds only 375 (type, published, grade E4). The `announced` date and the future statement rest on the 10-K (373, E2 in the chapter), which has no type, date or grade in the record. The sentence "no E1 source exists for a status claim" is absent. Correction: make `source` a list (375 and 373, each with type, published date and grade) and add `e1_available: false` or a note |
| 3 Three dates or "not found" | MATCH in form. `generally_available.value` begins "not found in a partner's own page" and then gives the vendor-reported availability, so it is not a clean date or "not found", and it does not say region or customer kind (the step asks for "your kind in your region"). Correction: `value: "not found"`, `vendor_reported: "OCI and Google Cloud A5X, source 375"`, `region: "not stated"` |
| 4 Who states each date | MATCH: all three dates carry `stated_by` |
| 5 Fiscal date to period | MATCH for `announced` (fiscal 2026 = 27 January 2025 to 25 January 2026; 25 January 2026 is a Sunday, 90-day arithmetic fine). `first_shipped` gives only the quarter end; add "fiscal Q3 2027 (27 July to 25 October 2026)", 90 days, a Sunday to Sunday check passes |
| 6 Peak figure | not applicable, stated in `precision` |
| 7 Future statements labelled, who | MATCH (`expected`, NVIDIA 10-K). Wording: "Overtaken by the shipping statement" is imprecise; the expectation window (26 July 2026 to 31 January 2027, ledger C3-C12) contains the shipping quarter, so "met inside the stated window" is exact |
| 8 Re-check date | MATCH: 2026-12-04 plus 90 days is 2027-03-04. The guide says "earlier of 90 days and any purchase decision"; no decision date is recorded, and `decision_use` says the contract states one; acceptable |
| Owner, second-person verifier, verified_on | MATCH in form (role titles). Definition of done also requires that "the verifier has opened the source"; the record shows only `verified_on`. Add `source_opened: true` |
| All statements labelled; as-of date | MATCH |

## 2. Recomputed numbers

MATCH = identical at printed precision. ROUNDING = last printed digit only. ERROR = wrong.

| Item (location) | Chapter | Recomputed | Status |
|---|---|---|---|
| 2X per 20 years (l. 232) | 3.5 percent | 3.53 | MATCH |
| 3 percent doubles in | 23.4 years (table) | 23.45 | MATCH |
| 2X per 1.5 years (l. 232) | 59 percent, not 52 | 58.7 | MATCH (RISC 59 vs 52 confirmed; gap 7 points) |
| Multicore 2X per 3.5 years | not stated in prose | 21.9 vs 23 printed | n/a; "approximate" wording is now correct |
| Implied doubling at 52, 23, 12, 3 percent | 1.7, 3.3, 6.1, 23.4 | 1.66, 3.34, 6.12, 23.45 | MATCH |
| TPU v1 ridge, MAC = 2 ops | 2,706; "near 2,700" (l. 77) | 92e12/34e9 = 2,705.9 | MATCH |
| TPU v1 ridge, MAC = 1 op | 1,353; paper "about 1,350" | 1,352.9 | MATCH (and 65,536 MAC x 700 MHz x 2 = 91.8 TOPS supports the two-ops reading of 92) |
| V100 ridge 125e12/900e9 | 139 | 138.9 | MATCH |
| A100 dense 312e12/1555e9 | 201 | 200.6 | MATCH |
| A100 with sparsity | 401 | 401.3 | MATCH |
| Peak ratio; bandwidth ratio | 2.50; 1.73 | 2.496; 1.728 | MATCH |
| Ridge rise V100 to A100 | 44 percent | 44.5 | MATCH |
| "73 percent more bandwidth" (l. 85) | 73 | 72.8 | MATCH |
| Epoch 4.1 and 5 times a year | 5.9 and 5.2 months | 5.89; 5.17 | MATCH |
| Ho 8, 5, 14 months | 2.83, 5.28, 1.81 | same | MATCH |
| "Bounds differ about a factor of three" | 3 | 5.28/1.81 = 2.91 | ROUNDING |
| "2.8 times a year (from 8 months)" (l. 131) | 2.8 | 2.83 (8.4 months, the body median, gives 2.69) | MATCH for 8 months; the chapter cites both 8 and 8.4 months, so state which |
| Tokens per parameter | 1.7 and 20 | 1.71; 20.0 | MATCH |
| GPT-3 over Transformer | about 14,000 | 13,652 | ROUNDING (order of magnitude stated) |
| Transformer FLOP 8 x 3.5 d x 9.5 TFLOPS | 2.3 x 10^19 | 2.298 x 10^19 | MATCH |
| Threshold over GPT-3 | about 32 | 31.85 | MATCH |
| Revenue FY2023/FY2022 | 1.4 | 1.414 | MATCH |
| FY2024/23, FY2025/24, FY2026/25 | 3.2, 2.4, 1.7 | 3.167, 2.424, 1.682 | MATCH |
| FY2026/FY2023 | 12.9 | 12.91 | MATCH |
| Q3 FY2027 Data Center over all FY2024 (l. 110) | 2.3 | 107,600/47,525 = 2.264 | ROUNDING (2.26 prints as 2.3) |
| Networking 1.5, Compute 2.6, FY2025 | 1.5; 2.6 | 1.515; 2.624 | MATCH |
| FY2026 Compute +59 percent, Networking +142 percent (filing) | 59; 142 | 162,361/102,196 = +58.9; 31,334/12,990 = +141.2 | MATCH for 59; 142 is not reproduced from the ledger amount (141) but is reproduced if Networking were 31,376: 193,737 - 162,361 = 31,376, giving +141.5 and the stated total exactly. Likely a transcription slip in ledger C3-C16 (31,334 for 31,376). The chapter avoids the amounts and uses only the total and the rates, which is safe. Fix the ledger |
| Capex Alphabet 91.4/52.5 | 1.7 | 1.741 | MATCH |
| Amazon 128.3/77.7 | 1.7 | 1.651 | ROUNDING (1.65 prints as 1.7) |
| Microsoft 115.948/64.551 | 1.8 | 1.796 | MATCH |
| Four production steps, FY2023 start (31 Jan 2022) to 25 Oct 2026 | "at most four years and nine months"; "under five years" | 4 y 8 m 25 d | MATCH |
| H100 announcement to ChatGPT | about eight months | 253 days = 8.3 months | MATCH |
| Trn1 GA to ChatGPT | seven weeks | 51 days = 7.3 weeks | MATCH |
| Q3 FY2027 is 13 weeks | 13-week quarter | Q2 ended 26 July 2026 (a Sunday) | 26 July to 25 October 2026 is 91 days = 13 weeks. MATCH |
| Chapter 2 ridge range (l. 239) | 247 to 315; H100 295 | Chapter 2 table: MI300X 247, H100 295, MI355X 315 | MATCH. The words "the ridge point did not rise further at BF16" are loose: 315 is 7 percent above 295, and Chapter 2 itself reports MI300X to MI355X +28 percent. Replace with "stayed within 247 to 315" |

Open input: l. 110 states Data Center revenue of USD 107.6 billion for Q3 FY2027, but the ledger quote (C3-C18) reads "Third-quarter revenue was $107.6 billion" and the ledger claim gives total revenue 115.8. Arithmetic favours Data Center: 107.6/2.10 = 51.2 as year-earlier (a Data Center level), whereas 115.8/2.10 = 55.1 would be a total-revenue level. Still inferential. Action: re-open source 375, quote the Data Center line itself, and correct the ledger limitation that says one quarter "now exceeds" FY2025 (107.6 < 115.186). The chapter wording is compatible with either reading only if the figure is Data Center; if it is total revenue, l. 110 ("Data Center revenue of USD 107.6 billion") and the "2.3 times" are wrong in kind.

## 3. Argument table and status register

Argument table (l. 137-145): 7 rows, 6 columns each, no missing cells.
- Chronological: 2012, 2015, 2017, 2017, 2020 (14 May), 2020 (GPT-3, 28 May), 2024. PASS.
- (s)/(b): only the two rows where the source states the next limit carry (s) (AlexNet: memory beside training time; first TPU: four of six applications bandwidth-limited). GPT-3 memory and network are (b), consistent with l. 91 and l. 320. The r1 recommendation is applied. PASS.
- One grade per source number: 332 appears as "E2 paper, E3 for 92 TOPS" in one cell and as "E2" in the register. Not a conflict (two claims in one source) but the only mixed cell; acceptable. 337 E3, 339 E2, 329 E3, 333 E3, 370 E3 identical in both tables. PASS.
- Announced vs shipped: rows keyed "2017, announced" and "2024, announced" are marked; A100 2020 and AlexNet are events. PASS.

Status register (l. 149-180): 30 rows, 4 columns each. Source numbers: all 96 numbers cited in the chapter (2, 14, 15, 203, 208, 209, 301-399 as listed) exist in `bibliography_03.md`, `bibliography_02.md` or the earlier-volume entries (2, 14, 15). No gaps in the cited set; the integration into `29_references.md` is still pending (links dead until `research/integrate_refs.py` runs).

Errors in the register:

| # | Location | Problem | Correction |
|---|---|---|---|
| R1 | l. 169, Blackwell shipping, keyed 2024 | The only dated statement is "Q4 of fiscal 2025, to 26 January 2025". The quarter began 28 October 2024; the source does not say shipping began in 2024. The row is also placed before Trainium2 (3 December 2024) and Trillium (16 December 2024), but the period ends after both. By the l. 182 rule (year of the first dated statement of the kind) it is 2025 or "2024 to 2025" | Key as "2024 or 2025 (quarter to 26 January 2025)" and place after the Trillium row, or state the ordering convention (by end of period named) |
| R2 | l. 159, H100 shipping, keyed 2022 | Same issue, smaller: the filing dates only "fiscal 2023, to 29 January 2023". 2022 is plausible from "starting in the third quarter" (row above) but is not what this source states | Add "(period 31 January 2022 to 29 January 2023)" or key "2022 to 2023" |
| R3 | l. 174, Ironwood, keyed 2025 | Row holds preview (24 November 2025) and GA (31 March 2026). A preview is not availability; the l. 182 rule says "a row that says announced is not availability". The year of the availability statement is 2026 | Split into two rows (2025 preview; 2026 generally available) or key 2026 and mention the preview |
| R4 | l. 154, TPU v3, 2018 | "Listed with a 2018 date" names no kind (announcement, deployment, GA), which l. 182 requires | State the kind the TPU v4 paper's table dates, or mark "kind of date not stated" |
| R5 | grades | Same kind of vendor status statement graded differently: GA/deployment statements are E4 (380, 381, 382, 383, 377, 385, 386, 387), but Trillium GA (379, l. 171) and Ironwood GA (379, l. 174) are E3, and MI300X "announced the availability" (388) is E3 while MI350 "unveiled" (389) is E4. Chapter 2 grades specifications E3 and unaudited vendor results E4 (l. 22). One source number (379) with a vendor documentation release note is graded consistently with itself but not with the other GA rows | Grade all vendor status statements E4, or define the rule once (announcement or specification E3, status statement E4) and apply it: 379 and 388 to E4 for their GA/availability claims, 389 to E3 for "unveiled". Update ledger C3-C33 and C3-C34 to match |
| R6 | l. 162, H200 | "shipping 'expected'" is quoted, not italic *expected* | Use *expected* (by NVIDIA), as at l. 177 and 180 |
| R7 | convention | Rows 2026 Vera Rubin (period to 25 October, release 17 November) and AMD Helios (3 November) are ordered by period end, other rows by statement date | State the convention in l. 182 (order by the date of the dated statement, and for fiscal periods by period end) |

"Year of availability" rule: l. 182 now defines the year as that of the first dated statement of the kind named, so announced rows (2017, 2022, 2023, 2024) are consistent with it; the exceptions are R1 to R4.

Grade of preprints: the script comment (l. 209) calls Ho et al. "E2, preprint". Chapter 2 defines E2 as a standard, regulator's text or peer-reviewed paper (l. 214); an arXiv preprint without a verified published version does not meet it. Hoffmann, Kaplan, Ho and Hernandez are all recorded "as preprints" in the text. Either state the published version or grade them E4 or E5 and keep the same grade in prose and script comment.

## 4. Mermaid diagram

Nine nodes (A to H, X); 8 edges. Limits: boxes 9 of 12 PASS; longest label "L4, L5: book's reading, tested later" is 36 characters (45) and 6 words (7) PASS; others 3 to 5 words, 20 to 29 characters PASS. No label truncated. The PNG (149 KB) is newer than the source (20:27 against 20:24); a render comparison was not possible.

Logic:
1. Round-1 point fixed: X now feeds H (demand into the ledger), not E.
2. Remaining: the chain D to E to F to G draws a hand-over (arithmetic, then memory, then interconnect, then facility). The chapter concludes the opposite for L1 to L2 ("coexistence is the better description", l. 7, 22, 320). The labels hedge ("named by sources", "one source", "book's reading"), but the arrows read as sequence. Suggest dashed edges from D to E, E to F, F to G, or a note in the caption "arrows show the order the book tests, not a hand-over".
3. F (L3, one vendor post) and G (L4, L5, book's reading) share class `geon-pattern`, so the caption's three evidence levels show as two styles. Use a distinct class for G.
4. No `classDef` lines in the source; none of the other `.mmd` files in the repo defines them either, so the engine presumably supplies them. Not an error.

## 5. Nordvik Region and Hansa Mutual (l. 343-347)

Every statement agrees with `docs/EXAMPLE_ORGANISATIONS.md` "In this book": Nordvik has no data centre of its own, regional shared-services platform and public cloud contract, heaviest work on a national or EuroHPC allocation, demand W2 and W3 at interactive latency, W4, W5 in hospital imaging, small W1, constraints data residency and public procurement. Hansa: commercial cloud inside the Union for agents and assistants, fixed-size inference estate in German colocation, research cluster for training and catastrophe-model work, compute outside the Union under export-control review. No identifiers, headcounts or new organisational facts appear. As-of 2026-12-04 agrees with the profile's December 2026 setting. Open (minor): the profile's "Where each fact appears" table lists no Chapter 3 row; either add Chapter 3 to the rows "Nordvik's mixed demand" and "Hansa's hybrid" or leave as is, since the chapter repeats only the profile's own words. The advice (name a generation and a delivery date; ask which accelerators the AI Factory sites chose; refresh as planning input) is labelled the book's reading.

## 6. Errors and corrections, by priority

| # | Location | Problem | Correction |
|---|---|---|---|
| 1 | l. 110, ledger C3-C18 | 107.6 billion is Data Center or total revenue, unresolved; ledger limitation wrong ("exceeds FY2025") | Re-open source 375, quote the Data Center line |
| 2 | l. 169, l. 159 (R1, R2) | Year keys not supported by the period named; Blackwell row out of date order | See R1, R2 |
| 3 | l. 174 (R3) | Ironwood row keyed by preview year | Split or key 2026 |
| 4 | l. 154 (R4) | TPU v3 date has no kind | Name the kind |
| 5 | l. 156-180 (R5) | E3 vs E4 for vendor status statements (379, 388, 389) | Apply one rule |
| 6 | Diagram | Arrows read as hand-over; F and G share a style | Dashed edges and a separate class |
| 7 | l. 239 | "the ridge point did not rise further at BF16" | "stayed within 247 to 315" |
| 8 | l. 209, l. 129 | Preprints graded E2 against the Chapter 2 definition | Re-grade or cite the published version |
| 9 | YAML l. 258-284 | Source 373 missing from `source`; no "no E1 exists" note; `generally_available` mixes "not found" with a vendor claim and omits region; Q3 FY2027 period not given; no `source_opened`; "Overtaken" wording | See section 1 |
| 10 | Ledger C3-C16 | Networking 31,334 likely 31,376 (193,737 - 162,361; +141.5 percent matches the printed 142) | Re-open 373 and correct |
| 11 | l. 162 (R6) | "expected" not italic | *expected* |
| 12 | l. 131 | 8 and 8.4 months both used for Ho | State "2.8 from the abstract's 8 months (2.7 from 8.4)" |
| 13 | Citations | Labels such as "Hennessy & Patterson", "Dean & Hölzle" print correctly in this version; the `format_citations` check was not run | Run `bookengine run format_citations --fix` and `audit_references` where the engine is installed |
| 14 | `29_references.md` | Entries 203 to 399 not integrated; chapter links dead | Run `research/integrate_refs.py`, then `renumber_sources --apply`, `format_citations --fix`, `update_reference_backlinks` |

## 7. What passed

Both code blocks parse and run, and are under 60 lines; every derived number reproduces (ROUNDING at 2.3, 1.7 and 14,000 only); the 3.5 versus 3 percent point and RISC 59 versus 52 are correct; TPU v1 2,706 versus the paper's 1,350 under the stated convention (1,353) is correct; V100 and A100 ridge points and ratios are correct; fiscal-calendar arithmetic is correct; the argument table is chronological, complete and marks (s) and (b) correctly; every cited source number exists in the research bibliographies; diagram within limits (9 boxes, at most 6 words, at most 36 characters); Nordvik and Hansa statements agree with the canonical profile.
